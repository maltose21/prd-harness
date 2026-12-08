"""Native delegation evidence shared by capture and replay."""
import json
import re

from prd_process_analyzer.utils import stringify_content

AGENT_ID = re.compile(r'(?m)^\s*agentId:\s*(a[0-9a-f]{8,32})(?=\s|$)')


def records(raw):
    for line, payload in enumerate(raw.splitlines(), 1):
        try:
            data = json.loads(payload)
        except (ValueError, UnicodeError):
            continue
        if isinstance(data, dict):
            yield line, data


def calls_and_results(rows):
    calls, returns = {}, {}
    for line, data in rows:
        message = data.get('message')
        if not isinstance(message, dict) or not isinstance(message.get('content'), list):
            continue
        for block in message['content']:
            if not isinstance(block, dict):
                continue
            if (message.get('role') == 'assistant' and block.get('type') == 'tool_use'
                    and block.get('name') in ('Agent', 'Task')):
                ident = block.get('id')
                if isinstance(ident, str) and ident:
                    calls.setdefault(ident, line)
            elif message.get('role') == 'user' and block.get('type') == 'tool_result':
                ident = block.get('tool_use_id')
                if isinstance(ident, str) and ident:
                    returns[ident] = (line, block)
    return calls, returns


def agent_ids(block):
    return set(AGENT_ID.findall(stringify_content(block.get('content'))))
