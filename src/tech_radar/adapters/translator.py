"""Cached Chinese translation adapter using hardened PublicFetchClient."""

from __future__ import annotations

import hashlib
import html
import json
import re
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

from tech_radar.adapters.content_enricher import (
    HN_COMMENT_PREFIX,
    _is_near_duplicate,
    _is_noise_sentence,
    clean_rss_boilerplate,
    trim_sentence,
)
from tech_radar.adapters.http_fetch import PublicFetchClient
from tech_radar.storage.sqlite_store import SqliteStore

_CJK_RE = re.compile(r"[\u4e00-\u9fff]")
_ASCII_ALPHA_RE = re.compile(r"[A-Za-z]")
_HTML_TAG_RE = re.compile(r"<[^>]+>")
_WS_RE = re.compile(r"\s+")
_LATEX_SUP2_RE = re.compile(r"\$\^2\$")
_LATEX_SUP3_RE = re.compile(r"\$\^3\$")
_LATEX_TIMES_RE = re.compile(r"\$\\times\$")
_ZERO_WIDTH_RE = re.compile(r"[\u200b\u200c\u200d\ufeff]")
_DANGLING_ELLIPSIS_RE = re.compile(r"(?:\s*[+\-/,:、，]|\s*(?:以及|和|与))\s*…$")
_AGENT_JOIN_RE = re.compile(r"Agent([工具的与和在可])")
_README_JOIN_RE = re.compile(r"README([跟踪使用提供包含支持])")
_CACHE_LANG = "zh-CN-v9"
_COMPAT_CACHE_LANGS = ("zh-CN-v9", "zh-CN-v8", "zh-CN-v7")
_DLR_DISTRIBUTOR_PLACEHOLDER = "__TECHPULSE_DISTRIBUTOR__"
_PRE_MT_REPLACEMENTS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"\bembodied\s+(?:ai|intelligence)\b", re.I), "具身智能"),
    (re.compile(r"\bopen[- ]weight\b", re.I), "开源权重"),
    (re.compile(r"\bactive\s+parameters?\b", re.I), "激活参数"),
    (re.compile(r"\bnative\s+generation\b", re.I), "原生生成"),
    (re.compile(r"\bpost[- ]training\b", re.I), "后训练"),
    (re.compile(r"\btraining\s+pipeline\b", re.I), "训练流程"),
    (re.compile(r"\bfor\s+any\s+model\b", re.I), "支持任意模型"),
    (re.compile(r"\bany\s+model\b", re.I), "任意模型"),
    (re.compile(r"\bmodel\s+page\b", re.I), "模型主页"),
    (re.compile(r"\btoken[- ]level\b", re.I), "Token 级"),
    (re.compile(r"\bcompact\s+tokens?\b", re.I), "紧凑 Token"),
    (re.compile(r"\bagent\s+harness\b", re.I), "Agent 运行框架"),
    (re.compile(r"\bagent\s+skills?\b", re.I), "Agent 技能"),
    (re.compile(r"\bresell\s+tokens?\b", re.I), "转售 Token"),
    (re.compile(r"\bCUDA\s+Graphs?\b", re.I), "CUDA Graph"),
    (re.compile(r"\bgenerally\s+available\b", re.I), "正式全面开放"),
    (re.compile(r"\bvibecod(?:ed|ing)\b", re.I), "Vibe Coding"),
    (re.compile(r"\bvibe[- ]cod(?:ed|ing)\b", re.I), "Vibe Coding"),
    (re.compile(r"\bMeet\s+Skydive\b"), "OpenAI 发布 Skydive"),
)
_CODEX_LIST_RE = re.compile(r"(Claude\s*Code[、,，\s]*)法典")
_EMBODIED_CTX_RE = re.compile(r"(?:具身|机器人|工厂|车间|TARSBOT)")
_TRAILING_ARTIFACT_RE = re.compile(r"(?:[_\*`]+|[\(（,，:：]\s*)$")
_CJK_ASCII_AI_RE = re.compile(r"([\u4e00-\u9fff])(Agent|AI)(?=[\u4e00-\u9fff\s，。；：！？]|$)")
_AI_CJK_RE = re.compile(r"(?<![A-Za-z0-9])(Agent|AI)([\u4e00-\u9fff])")


def _pre_normalize_for_mt(text: str) -> str:
    out = text
    for pat, repl in _PRE_MT_REPLACEMENTS:
        out = pat.sub(repl, out)
    return out

_TERM_REPLACEMENTS: tuple[tuple[str, str], ...] = (
    ("法学硕士", "大语言模型(LLM)"),
    ("变形金刚", "Transformers"),
    ("爱马仕代理", "Hermes Agent"),
    ("爱马仕桌面", "Hermes Desktop"),
    ("光标插件", "Cursor 插件"),
    ("运行一组机器人", "编排运行多个编程 Agent"),
    ("代理限制数量", "Agent 额度上限"),
    ("代理限制", "Agent 额度限制"),
    ("紧凑代理模型", "紧凑型 Agent 模型"),
    ("爆炸半径感知", "变更影响面感知"),
    ("标记为搅拌机", "关联 Blender"),
    ("搅拌机", "Blender"),
    ("环路变压器", "循环 Transformer"),
    ("循环变压器", "循环 Transformer"),
    ("解码器专用转换器", "Decoder-only Transformer"),
    ("解码器转换器", "Decoder Transformer"),
    ("美人鱼的污点", "低质量 Mermaid 图表"),
    ("美人鱼污水", "低质量 Mermaid 图表"),
    ("没有美人鱼 slop", "无低质量 Mermaid 图表"),
    ("没有美人鱼的污点", "无低质量 Mermaid 图表"),
    ("美人鱼 slop", "低质量 Mermaid 图表"),
    ("美人鱼图表", "Mermaid 图表"),
    ("拥抱面部空间", "Hugging Face Spaces"),
    ("拥抱面部", "Hugging Face"),
    ("拥抱脸", "Hugging Face"),
    ("火爬本地", "Firecrawl 本地版"),
    ("出血通道", "前沿尝鲜(bleeding)发布通道"),
    ("出血边缘", "前沿尝鲜(bleeding-edge)"),
    ("代理记忆系统", "Agent 记忆系统"),
    ("代理记忆", "Agent 记忆"),
    ("机器人使用代理", "机器人交互智能体(Agent)"),
    ("火行云", "Firecrawl Cloud"),
    ("火爬", "Firecrawl"),
    ("跨线束", "跨评测框架(Harness)"),
    ("基准线束", "评测基准框架(Harness)"),
    ("评估线束", "评测框架(Harness)"),
    ("测试线束", "测试框架(Harness)"),
    ("代理线束", "Agent 运行框架(Harness)"),
    ("每个银行的", "每个记忆库(Per-Bank)的"),
    ("每个银行", "每个记忆库(Per-Bank)"),
    ("记忆银行", "记忆库(Memory Bank)"),
    ("开放模式", "开源权重模型"),
    ("开放模型", "开源权重模型"),
    ("旗舰型号", "旗舰模型"),
    ("扩散器权重", "Diffusers 权重"),
    ("局部推理精度", "本地推理精度"),
    ("AI Agent商", "代理商"),
    ("Agent商", "代理商"),
    ("编码代理", "编程 Agent"),
    ("人工智能代理", "AI Agent"),
    ("AI 代理", "AI Agent"),
    ("AI代理", "AI Agent"),
    ("您的代理", "您的 Agent"),
    ("成为代理", "成为 Agent"),
    ("和代理", "与 Agent"),
    ("自主代理", "自主 Agent"),
    ("个人代理", "个人 Agent"),
    ("搜索代理", "搜索 Agent"),
    ("代理技能", "Agent 技能"),
    ("代理工具", "Agent 工具"),
    ("代理框架", "Agent 框架"),
    ("代理本土", "Agent 原生"),
    ("软件代理原生化", "软件 Agent 原生化"),
    ("多代理", "多 Agent"),
    ("座席", "AI Agent"),
    ("错误搜寻", "漏洞挖掘"),
    ("错误查找", "漏洞挖掘"),
    ("斜线命令", "斜杠命令"),
    ("参与文件夹脚手架", "渗透项目脚手架"),
    ("编辑图设计", "出版级图表设计"),
    ("研究神器", "研究复现仓库"),
    ("精益 4", "Lean 4"),
    ("精益4", "Lean 4"),
    ("多模式模型", "多模态模型"),
    ("多模式", "多模态"),
    ("硬底片", "难负样本(Hard Negatives)"),
    ("即时精炼", "提示词精炼"),
    ("LLM 转数", "LLM 调用轮次"),
    ("本机 UI 或差异", "原生界面或代码 Diff"),
    ("本机读取", "原生读取"),
    ("无代币成本", "无 Token 成本"),
    ("无令牌成本", "无 Token 成本"),
    ("单独令牌限制", "独立 Token 限制"),
    ("令牌限制", "Token 限制"),
    ("令牌消耗", "Token 消耗"),
    ("令牌数", "Token 数"),
    ("输入令牌", "输入 Token"),
    ("输出令牌", "输出 Token"),
    ("上下文令牌", "上下文 Token"),
    ("代币生成", "Token 生成"),
    ("输入标记", "输入 Token"),
    ("集线器/代理", "Hub/Agent 控制面"),
    ("交易代理", "交易 Agent"),
    ("编码部分", "编程分类"),
    ("边缘搜索", "Marginalia 搜索引擎"),
    ("令牌配额", "Token 配额"),
    ("令牌嵌入", "Token 嵌入"),
    ("NASM 程序集", "NASM 汇编语言"),
    ("麻省理工学院许可", "MIT 开源协议"),
    ("模型重量", "模型权重"),
    ("开放重量", "开源权重"),
    ("开放权重", "开源权重"),
    ("数据集代理", "Datasette Agent"),
    ("Claude代码", "Claude Code"),
    ("特工技能", "Agent 技能"),
    ("光标等", "Cursor 等"),
    ("双子座的决定", "Gemini Decision"),
    ("活动参数", "激活参数"),
    ("完整的降价", "完整 Markdown"),
    ("提供商代币", "厂商密钥"),
    ("从本地结帐安装", "从本地检出安装"),
    ("代理利用", "Agent 运行框架"),
    ("代理模式", "Agent 模式"),
    ("运行代理", "运行 Agent"),
    ("代理工作", "Agent 任务"),
    ("代理和推理评估", "Agent 与推理评测"),
    ("本地一代", "原生生成"),
    ("您的 Agent IDE 内的机器人", "Agent IDE 内置自动化 Bot"),
    ("马尾辫5", "Ponytail 5"),
    ("俳句编码冲刺", "Haiku 编码冲刺"),
    ("打字稿", "TypeScript"),
    ("转售代币", "转售 Token"),
    ("沙箱-精灵", "Sandbox Sprites"),
    ("船舶代理", "交付 Agent"),
    ("帐户", "账户"),
    ("：。", "。"),
    ("（ 使用说明 ）", ""),
    ("长视野", "长程(Long-Horizon)"),
    ("实体视觉", "具身视觉"),
    ("实体人工智能", "具身智能"),
    ("克劳德", "Claude"),
    ("思想链", "思维链(CoT)"),
    ("思维链（CoT）", "思维链(CoT)"),
    ("存储库", "开源仓库"),
    ("本自述文件", "该项目 README"),
    ("自述文件", "README"),
    ("代币费用", "Token 费用"),
    ("代币消耗", "Token 消耗"),
    ("四分之一的代币", "四分之一的 Token"),
    ("减少思考标记", "减少推理 Token"),
    ("思考标记", "推理 Token"),
    ("认识跳伞", "OpenAI 发布 Skydive"),
    ("OpenAI 跳伞", "OpenAI Skydive"),
    ("OpenAI跳伞", "OpenAI Skydive"),
    ("跳伞替代品", "Skydive 开源替代方案"),
    ("跳伞的开源替代", "Skydive 开源替代"),
    ("开放天空", "Opensky"),
    ("装备智能", "具身智能"),
    ("任何型号", "任意模型"),
    ("型号页面", "模型主页"),
    ("该型号的", "该模型的"),
    ("培训管道", "训练流程"),
    ("培训后", "后训练"),
    ("紧凑令牌", "紧凑 Token"),
    ("令牌级", "Token 级"),
    ("3T级模式", "3T 级模型"),
    ("Agent 模式，也是我们", "Agent 模型，也是我们"),
    ("固定模型的粗糙边缘", "打磨并修复了模型的细节短板"),
    ("前面：", "本期看点："),
    ("克登利夫", "Kdenlive"),
    ("怪异机器编程", "Weird Machine 编程"),
    ("奇怪的机器编程", "Weird Machine 编程"),
    ("屏幕代理", "屏幕 Agent"),
    ("代理客户研究", "Agent 客户研究"),
    ("代理世界模型", "Agent 世界模型"),
    ("代理工程", "Agent 工程"),
    ("对于代理来说", "对于 Agent 来说"),
    ("LLM 规划师的操纵器", "面向 LLM 规划器的 GUI 执行模型"),
    ("微型变压器", "微型 Transformer"),
    ("小型变压器", "小型 Transformer"),
    ("视觉变压器", "Vision Transformer"),
    ("CUDA 图形", "CUDA Graph"),
    ("普遍可用", "正式全面开放"),
    ("领域的野兽", "领域的强悍表现"),
    ("询问 HN：", "Ask HN："),
    ("询问 HN:", "Ask HN："),
    ("问 HN：", "Ask HN："),
    ("问 HN:", "Ask HN："),
    ("展示 HN：", "Show HN："),
    ("展示 HN:", "Show HN："),
    ("告诉 HN：", "Tell HN："),
    ("告诉 HN:", "Tell HN："),
    ("我的代理", "我的 Agent"),
    ("与代理合作", "与 Agent 协作"),
    ("这些代理", "这些 Agent"),
    ("vivicoded", "Vibe Coding"),
    ("氛围编码", "Vibe Coding"),
    ("全模式", "全模态"),
    ("双子座氦气", "Gemini Helium"),
    ("元间谍对缪斯对话", "Meta 被指监听 Muse 对话"),
    ("缪斯火花", "Muse Spark"),
    ("缪斯微光", "Muse Glimmer"),
    ("缪斯余烬", "Muse Ember"),
    ("缪斯视频", "Muse Video"),
    ("缪斯对话", "Muse 对话"),
    ("缪斯网络", "Muse Network"),
    ("人类的拨浪鼓语言", "Anthropic 的 Rattle 语言"),
    ("本地型号", "本地模型"),
    ("线束适配器", "框架适配器(Harness)"),
    ("精益证明", "Lean 形式化证明"),
    ("闪存模型", "Flash 轻量模型"),
    ("纸质 ID", "论文 ID"),
    ("仅重量", "仅权重"),
    ("变压器电路", "Transformer 回路"),
    ("《神鬼寓言 5》", "Fable 5"),
    ("《神鬼寓言》", "Fable"),
    ("验证库箱", "验证 Crate 包"),
    ("要求和确保契约", "requires / ensures 契约"),
    ("硬连线硬件", "硬件级开关"),
)

_TOKEN_TERM_RE = re.compile(
    r"(?:(?<=零)|(?<=无)|(?<=多)|(?<=少)|(?<=个)|(?<=独立)|(?<=上下文)|"
    r"(?<=思考)|(?<=推理)|(?<=输出)|(?<=输入)|(?<=万)|(?<=千)|(?<=百万)|(?<=\d))"
    r"\s*(?:个\s*|或更多\s*)?(?:代币|令牌)"
)


def polish_technical_chinese(text: str) -> str:
    """Fix common machine-translation errors on AI, Agent, LLM, and engineering terminology."""
    raw = _ZERO_WIDTH_RE.sub("", (text or "").strip())
    out = html.unescape(html.unescape(_HTML_TAG_RE.sub(" ", raw)))
    out = _LATEX_SUP2_RE.sub("²", out)
    out = _LATEX_SUP3_RE.sub("³", out)
    out = _LATEX_TIMES_RE.sub("×", out)
    out = out.replace("[!", "").replace("](", " ").replace("...", "…")
    out = out.replace("代理商", _DLR_DISTRIBUTOR_PLACEHOLDER)
    for wrong, right in _TERM_REPLACEMENTS:
        out = out.replace(wrong, right)
    out = _TOKEN_TERM_RE.sub(" Token", out)
    out = out.replace(_DLR_DISTRIBUTOR_PLACEHOLDER, "代理商")
    out = _AGENT_JOIN_RE.sub(r"Agent \1", out)
    out = _README_JOIN_RE.sub(r"README \1", out)
    out = _CODEX_LIST_RE.sub(r"\1Codex", out)
    out = re.sub(r"作品\s*(\d+(?:\.\d+)?)", r"Opus \1", out)
    out = re.sub(r"十四行诗\s*(\d+(?:\.\d+)?)", r"Sonnet \1", out)
    out = out.replace("`", "")
    if "嵌入式人工智能" in out and _EMBODIED_CTX_RE.search(out):
        out = out.replace("嵌入式人工智能", "具身智能")
    out = _CJK_ASCII_AI_RE.sub(r"\1 \2", out)
    out = _AI_CJK_RE.sub(r"\1 \2", out)
    out = out.replace("。。", "。").replace(".。", "。").replace("：。", "。")
    out = _DANGLING_ELLIPSIS_RE.sub("…", out)
    out = _TRAILING_ARTIFACT_RE.sub("", out)
    return _WS_RE.sub(" ", out).strip()


def needs_chinese_translation(text: str) -> bool:
    """Return True if text is non-Chinese prose or low-CJK bilingual mix."""
    s = (text or "").strip()
    if not s:
        return False
    ascii_cnt = len(_ASCII_ALPHA_RE.findall(s))
    cjk_cnt = len(_CJK_RE.findall(s))
    if cjk_cnt == 0:
        return ascii_cnt >= 10 and (" " in s or ascii_cnt >= 20)
    if ":" in s or "：" in s:
        tail = re.split(r"[:：]", s, maxsplit=1)[1]
        tail_ascii = len(_ASCII_ALPHA_RE.findall(tail))
        tail_cjk = len(_CJK_RE.findall(tail))
        if tail_ascii >= 12 and tail_cjk < 4 and (cjk_cnt / max(1, ascii_cnt + cjk_cnt)) < 0.35:
            return True
    if ascii_cnt < 20:
        return False
    return (cjk_cnt / max(1, ascii_cnt + cjk_cnt)) < 0.28


def text_hash_key(text: str) -> str:
    return hashlib.sha256(text.strip().encode("utf-8")).hexdigest()[:24]


class ChineseTranslator:
    """Translates English technical summaries & structured fields with SQLite caching."""

    def __init__(self, fetcher: PublicFetchClient) -> None:
        self._fetcher = fetcher
        self._mymemory_exhausted = False

    def _translate_via_gtx(self, text: str, deadline_monotonic: float) -> str | None:
        q = urllib.parse.quote(text[:1400])
        url = (
            "https://translate.googleapis.com/translate_a/single"
            f"?client=gtx&sl=auto&tl=zh-CN&dt=t&q={q}"
        )
        is_live = getattr(self._fetcher, "_transport", None) is None
        for attempt in range(3):
            if time.monotonic() >= deadline_monotonic:
                return None
            try:
                resp = self._fetcher.get(url, deadline_monotonic=deadline_monotonic)
                if resp.status_code != 200:
                    if (resp.status_code == 429 or resp.status_code >= 500) and attempt < 2:
                        if is_live:
                            time.sleep(0.6 * (attempt + 1))
                        continue
                    return None
                data = json.loads(resp.text)
                if not isinstance(data, list) or not data or not isinstance(data[0], list):
                    return None
                parts = [str(seg[0]) for seg in data[0] if isinstance(seg, list) and seg and seg[0]]
                joined = "".join(parts).strip()
                return joined or None
            except Exception:
                if attempt < 2:
                    continue
                return None
        return None

    def _translate_via_mymemory(self, text: str, deadline_monotonic: float) -> str | None:
        # Guard against MyMemory's 480-char truncation or daily quota exhaustion
        if self._mymemory_exhausted or "\n" in text or len(text) > 480:
            return None
        params = urllib.parse.urlencode({"q": text[:480], "langpair": "en|zh-CN"})
        url = f"https://api.mymemory.translated.net/get?{params}"
        resp = self._fetcher.get(url, deadline_monotonic=deadline_monotonic)
        if resp.status_code == 429:
            self._mymemory_exhausted = True
            return None
        if resp.status_code != 200:
            return None
        data = json.loads(resp.text)
        translated = str((data.get("responseData") or {}).get("translatedText") or "").strip()
        if not translated or "MYMEMORY WARNING" in translated.upper():
            self._mymemory_exhausted = True
            return None
        return translated

    def _fetch_translation(self, text: str, deadline_monotonic: float) -> tuple[str, str] | None:
        if time.monotonic() >= deadline_monotonic:
            return None
        prepped = _pre_normalize_for_mt(text)
        res = self._translate_via_gtx(prepped, deadline_monotonic)
        if res and (not needs_chinese_translation(text) or _CJK_RE.search(res)):
            return res, "gtx"
        if time.monotonic() >= deadline_monotonic or self._mymemory_exhausted:
            return None
        try:
            res = self._translate_via_mymemory(prepped, deadline_monotonic)
            if res and (not needs_chinese_translation(text) or _CJK_RE.search(res)):
                return res, "mymemory"
        except Exception:
            pass
        return None

    def translate_batch(
        self,
        *,
        items: dict[str, str],
        store: SqliteStore,
        now_utc: datetime,
        deadline_seconds: float = 25.0,
    ) -> dict[str, str]:
        """Translate key -> English text into Chinese, checking SQLite cache first."""
        results: dict[str, str] = {}
        pending: list[tuple[str, str, str]] = []  # (key, hash, source_text)

        for key, raw_text in items.items():
            cleaned = (raw_text or "").strip()
            if not needs_chinese_translation(cleaned):
                if cleaned:
                    results[key] = polish_technical_chinese(cleaned)
                continue
            thash = text_hash_key(cleaned)
            cached = store.get_translation_cache_any(thash, _COMPAT_CACHE_LANGS)
            if cached is not None and _CJK_RE.search(cached):
                results[key] = polish_technical_chinese(cached)
            else:
                pending.append((key, thash, cleaned))

        if not pending:
            return results

        deadline = time.monotonic() + deadline_seconds
        to_cache: list[tuple[str, str, str]] = []  # (thash, zh_text, provider)
        consecutive_failures = 0

        with ThreadPoolExecutor(max_workers=5) as pool:
            fut_map = {
                pool.submit(self._fetch_translation, src, deadline): (key, thash)
                for key, thash, src in pending
            }
            for fut in as_completed(fut_map):
                key, thash = fut_map[fut]
                try:
                    out = fut.result()
                except Exception:
                    out = None
                if out is None:
                    consecutive_failures += 1
                    if consecutive_failures >= 5:
                        for rem in fut_map:
                            rem.cancel()
                        break
                    continue
                consecutive_failures = 0
                zh_text, provider = out
                polished = polish_technical_chinese(zh_text)
                results[key] = polished
                to_cache.append((thash, polished, provider))

        for thash, zh_text, provider in to_cache:
            store.put_translation_cache(
                text_hash=thash,
                target_lang=_CACHE_LANG,
                translated_text=zh_text,
                provider=provider,
                created_at_utc=now_utc,
            )

        return results

    def _translate_packed_item(
        self,
        segments: list[str],
        deadline_monotonic: float,
    ) -> tuple[list[str], list[tuple[str, str, str]]] | None:
        """Translate multiple short segments without leaking untranslated English."""
        cache_writes: list[tuple[str, str, str]] = []
        if len(segments) == 1:
            out = self._fetch_translation(segments[0], deadline_monotonic)
            if out is None:
                return None
            zh_text, provider = out
            polished = polish_technical_chinese(zh_text)
            if needs_chinese_translation(segments[0]) and not _CJK_RE.search(polished):
                return None
            cache_writes.append((text_hash_key(segments[0]), polished, provider))
            return [polished], cache_writes

        joined = "\n".join(seg.replace("\n", " ").strip() for seg in segments)
        out = self._fetch_translation(joined, deadline_monotonic)
        if out is not None:
            zh_joined, provider = out
            lines = [ln.strip() for ln in zh_joined.splitlines() if ln.strip()]
            if len(lines) == len(segments) and all(
                not needs_chinese_translation(src) or bool(_CJK_RE.search(ln))
                for src, ln in zip(segments, lines, strict=True)
            ):
                polished_lines = [polish_technical_chinese(ln) for ln in lines]
                cache_writes.append((text_hash_key(joined), "\n".join(polished_lines), provider))
                for src_seg, zh_seg in zip(segments, polished_lines, strict=True):
                    cache_writes.append((text_hash_key(src_seg), zh_seg, provider))
                return polished_lines, cache_writes

        # Fallback per segment if the provider merged newlines
        out_segments: list[str] = []
        any_ok = False
        for seg_idx, seg in enumerate(segments):
            seg_out = self._fetch_translation(seg, deadline_monotonic)
            if seg_out is not None:
                p_seg = polish_technical_chinese(seg_out[0])
                if not needs_chinese_translation(seg) or _CJK_RE.search(p_seg):
                    any_ok = True
                    out_segments.append(p_seg)
                    cache_writes.append((text_hash_key(seg), p_seg, seg_out[1]))
                    continue
            # Never pass untranslated English overview through as Chinese; drop failed feature stubs
            if seg_idx == 0 and needs_chinese_translation(seg):
                return None
            out_segments.append(
                "" if needs_chinese_translation(seg) else polish_technical_chinese(seg)
            )
        if not any_ok:
            return None
        return out_segments, cache_writes

    def translate_structured_batch(
        self,
        *,
        items: dict[str, tuple[str, list[str]]],
        store: SqliteStore,
        now_utc: datetime,
        deadline_seconds: float = 50.0,
    ) -> dict[str, tuple[str, list[str]]]:
        """Translate entity_id -> (overview, features) cleanly with SQLite cache & dedup."""
        slot_values: dict[str, list[str]] = {}
        slot_prefixes: dict[str, dict[int, str]] = {}
        pending: list[tuple[str, list[int], list[str]]] = []
        completed_keys: set[str] = set()

        for key, (raw_ov, raw_feats) in items.items():
            slots: list[str] = [clean_rss_boilerplate(raw_ov)]
            prefixes_for_key: dict[int, str] = {}
            for raw_f in raw_feats:
                if not raw_f or not raw_f.strip():
                    continue
                idx_f = len(slots)
                if raw_f.startswith(HN_COMMENT_PREFIX):
                    prefixes_for_key[idx_f] = HN_COMMENT_PREFIX
                    slots.append(clean_rss_boilerplate(raw_f.removeprefix(HN_COMMENT_PREFIX)))
                else:
                    slots.append(clean_rss_boilerplate(raw_f))
            slot_prefixes[key] = prefixes_for_key

            need_idxs: list[int] = []
            need_texts: list[str] = []
            for idx, txt in enumerate(slots):
                if not txt:
                    continue
                if not needs_chinese_translation(txt):
                    slots[idx] = polish_technical_chinese(txt)
                    continue
                cached = store.get_translation_cache_any(text_hash_key(txt), _COMPAT_CACHE_LANGS)
                if cached is not None and _CJK_RE.search(cached):
                    slots[idx] = polish_technical_chinese(cached)
                else:
                    need_idxs.append(idx)
                    need_texts.append(txt)

            # Check whole packed cache hit when >= 2 segments missed individually
            if len(need_texts) >= 2:
                packed_key = "\n".join(t.replace("\n", " ").strip() for t in need_texts)
                packed_hit = store.get_translation_cache_any(
                    text_hash_key(packed_key), _COMPAT_CACHE_LANGS
                )
                if packed_hit is not None:
                    lines = [ln.strip() for ln in packed_hit.splitlines() if ln.strip()]
                    if len(lines) == len(need_texts) and all(_CJK_RE.search(ln) for ln in lines):
                        for idx, ln in zip(need_idxs, lines, strict=True):
                            slots[idx] = polish_technical_chinese(ln)
                        need_idxs = []
                        need_texts = []

            slot_values[key] = slots
            if need_idxs:
                pending.append((key, need_idxs, need_texts))
            else:
                completed_keys.add(key)

        if pending:
            deadline = time.monotonic() + deadline_seconds
            to_cache: list[tuple[str, str, str]] = []
            consecutive_failures = 0

            with ThreadPoolExecutor(max_workers=3) as pool:
                fut_map = {
                    pool.submit(self._translate_packed_item, texts, deadline): (key, idxs)
                    for key, idxs, texts in pending
                }
                for fut in as_completed(fut_map):
                    key, idxs = fut_map[fut]
                    try:
                        out = fut.result()
                    except Exception:
                        out = None
                    if out is None:
                        consecutive_failures += 1
                        if consecutive_failures >= 12:
                            for rem in fut_map:
                                rem.cancel()
                            break
                        continue
                    consecutive_failures = 0
                    translated_segs, writes = out
                    for idx, zh_seg in zip(idxs, translated_segs, strict=True):
                        slot_values[key][idx] = zh_seg
                    completed_keys.add(key)
                    to_cache.extend(writes)

            for thash, zh_text, provider in to_cache:
                store.put_translation_cache(
                    text_hash=thash,
                    target_lang=_CACHE_LANG,
                    translated_text=zh_text,
                    provider=provider,
                    created_at_utc=now_utc,
                )

        # Normalize, polish, and deduplicate only actually completed/Chinese items
        structured_results: dict[str, tuple[str, list[str]]] = {}
        for key, slots in slot_values.items():
            if key not in completed_keys:
                continue
            zh_ov = trim_sentence(polish_technical_chinese(slots[0] if slots else ""), 220)
            zh_feats: list[str] = []
            key_prefixes = slot_prefixes.get(key, {})
            for idx_f, raw_f in enumerate(slots[1:], start=1):
                pref = key_prefixes.get(idx_f, "")
                max_len = 175 if pref else 150
                polished_body = trim_sentence(polish_technical_chinese(raw_f), max_len)
                if not polished_body or _is_noise_sentence(polished_body):
                    continue
                seen_norm = [
                    zh_ov,
                    *(f.removeprefix(HN_COMMENT_PREFIX) for f in zh_feats),
                ]
                if _is_near_duplicate(polished_body, seen_norm):
                    continue
                zh_feats.append(f"{pref}{polished_body}")
                if len(zh_feats) >= 3:
                    break
            structured_results[key] = (zh_ov, zh_feats)

        return structured_results

    def translate_titles_batch(
        self,
        *,
        titles: dict[str, str],
        store: SqliteStore,
        now_utc: datetime,
        deadline_seconds: float = 20.0,
        max_output_chars: int = 120,
    ) -> dict[str, str]:
        """Batch-translate English titles/overviews with char-bounded chunks & circuit breaker."""
        results: dict[str, str] = {}
        pending: list[tuple[str, str]] = []
        for eid, raw_title in titles.items():
            cleaned = _WS_RE.sub(" ", (raw_title or "")).strip()
            if not cleaned:
                continue
            if not needs_chinese_translation(cleaned):
                results[eid] = trim_sentence(polish_technical_chinese(cleaned), max_output_chars)
                continue
            cached = store.get_translation_cache_any(text_hash_key(cleaned), _COMPAT_CACHE_LANGS)
            if cached is not None and _CJK_RE.search(cached):
                results[eid] = trim_sentence(polish_technical_chinese(cached), max_output_chars)
            else:
                pending.append((eid, cleaned))

        if not pending:
            return results

        deadline = time.monotonic() + deadline_seconds
        chunks: list[list[tuple[str, str]]] = []
        cur_chunk: list[tuple[str, str]] = []
        cur_chars = 0
        for item in pending:
            seg_len = len(item[1]) + 1
            if cur_chunk and (len(cur_chunk) >= 8 or cur_chars + seg_len > 950):
                chunks.append(cur_chunk)
                cur_chunk = [item]
                cur_chars = seg_len
            else:
                cur_chunk.append(item)
                cur_chars += seg_len
        if cur_chunk:
            chunks.append(cur_chunk)

        to_cache: list[tuple[str, str, str]] = []
        consecutive_failures = 0
        with ThreadPoolExecutor(max_workers=3) as pool:
            fut_map = {
                pool.submit(
                    self._translate_packed_item, [t for _, t in chunk], deadline
                ): chunk
                for chunk in chunks
            }
            for fut in as_completed(fut_map):
                chunk = fut_map[fut]
                try:
                    out = fut.result()
                except Exception:
                    out = None
                if out is None:
                    consecutive_failures += 1
                    if consecutive_failures >= 10:
                        for rem in fut_map:
                            rem.cancel()
                        break
                    continue
                consecutive_failures = 0
                translated_segs, writes = out
                for (eid, _), zh_seg in zip(chunk, translated_segs, strict=True):
                    if _CJK_RE.search(zh_seg):
                        results[eid] = trim_sentence(
                            polish_technical_chinese(zh_seg), max_output_chars
                        )
                to_cache.extend(writes)

        for thash, zh_text, provider in to_cache:
            store.put_translation_cache(
                text_hash=thash,
                target_lang=_CACHE_LANG,
                translated_text=zh_text,
                provider=provider,
                created_at_utc=now_utc,
            )
        return results
