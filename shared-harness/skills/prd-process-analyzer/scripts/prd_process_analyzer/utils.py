"""Small pure helpers used by the transcript scanner."""

import json
import os

from .patterns import (
    MEMORY_FILE_RE,
    MEMORY_SLUG_RE,
    NONHUMAN_CONTAINS_HEAD,
    NONHUMAN_HEAD,
    STRIP_TAGS,
    SUBAGENT_METRIC_RE,
    TOOL_RESULT_ERROR_RE,
)


def is_human_text(text):
    """Return (is_human, stripped_text) for user content text."""
    if not text or not text.strip():
        return False, ''
    stripped = STRIP_TAGS.sub('', text).strip()
    if not stripped:
        return False, ''
    head = stripped[:60]
    for prefix in NONHUMAN_HEAD:
        if head.startswith(prefix):
            return False, ''
    for marker in NONHUMAN_CONTAINS_HEAD:
        if head.startswith(marker):
            return False, ''
    return True, stripped


def extract_text(content):
    """Extract visible text from a Claude message content field."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict) and block.get('type') == 'text':
                parts.append(block.get('text', ''))
        return ' '.join(parts)
    return ''


def count_image_blocks(content):
    """Count image blocks in a message content field."""
    if not isinstance(content, list):
        return 0
    return sum(
        1 for block in content
        if isinstance(block, dict) and block.get('type') == 'image')


def stringify_content(content):
    """Convert tool_result content to stable text for matching and error snippets."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict):
                parts.append(str(block.get('text') or block.get('content') or block))
            else:
                parts.append(str(block))
        return '\n'.join(parts)
    return json.dumps(content, ensure_ascii=False) if content is not None else ''


def tool_result_failed(block):
    """Detect tool failure. Prefer is_error, then fall back to known error text."""
    if block.get('is_error') is True:
        return True
    if block.get('is_error') is False:
        return False
    return bool(TOOL_RESULT_ERROR_RE.search(stringify_content(block.get('content'))))


def add_regex_counts(text, pattern, target):
    """Add regex matches from trusted text into a counter dict."""
    if not text:
        return
    for match in pattern.findall(text):
        if isinstance(match, str) and match.endswith('-xxx'):
            continue
        target[match] = target.get(match, 0) + 1


def load_memory_slug_patterns(transcript_path):
    """Build memory slug allowlist from transcript sibling memory/*.md files."""
    memory_dir = os.path.join(os.path.dirname(transcript_path), 'memory')
    patterns = {}
    try:
        names = os.listdir(memory_dir)
    except OSError:
        return patterns
    for name in names:
        if not name.endswith('.md') or name == 'MEMORY.md':
            continue
        slug = name[:-3]
        patterns[slug] = None
    return patterns


def add_memory_counts(text, result, memory_slug_patterns):
    """Count visible natural-text memory references only."""
    if not text:
        return
    add_regex_counts(text, MEMORY_FILE_RE, result['memory_files'])
    if memory_slug_patterns:
        for slug in memory_slug_patterns:
            if slug in text:
                result['memory_slugs'][slug] = result['memory_slugs'].get(slug, 0) + 1
    else:
        add_regex_counts(text, MEMORY_SLUG_RE, result['memory_slugs'])


def add_subagent_metrics(text, result):
    """Extract subagent token/duration metrics from trusted subagent result text."""
    if not text:
        return
    for match in SUBAGENT_METRIC_RE.finditer(str(text)):
        result['subagent_metrics'].append({
            'tokens': match.group(1), 'duration_ms': match.group(2)})
