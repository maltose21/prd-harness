export const meta = {
  name: 'core-semantic-audit',
  description: 'Audit Core-layer KB assertions against real code semantics (find + adversarial verify)',
  readOnly: true,
  advisoryOnly: true,
  writeBoundaryNote: '本工作流只做 Core 知识与代码语义的只读审计。确认发现也是 advisory，不直接改 knowledge/core；落地必须经用户确认后走 /sync-core 或 /ground-check 汇总路由。',
  phases: [
    { title: 'Find', detail: '9 modules in parallel: check each [core:] assertion vs anchored code' },
    { title: 'Verify', detail: 'adversarially re-check each suspected finding, default to innocent' },
  ],
}

const ROOT = process.cwd()
const KB = ROOT + '/knowledge/core'
const SDK = ROOT + '/knowledge/code-context/virtual-card-sdk'

const MODULES = [
  'claim-fund', 'transfer-gift', 'meal-card', 'my-cards',
  'shop-display', 'settlement', 'recharge', 'global', 'recommendation',
]

const FIND_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['module', 'assertionsChecked', 'findings'],
  properties: {
    module: { type: 'string' },
    assertionsChecked: { type: 'integer', description: 'how many [core:] anchored assertions you actually opened code for' },
    findings: {
      type: 'array',
      items: {
        type: 'object',
        additionalProperties: false,
        required: ['claim', 'anchor', 'codeReality', 'mismatchType', 'severity', 'confidence'],
        properties: {
          claim: { type: 'string', description: 'the KB assertion text, verbatim or close' },
          anchor: { type: 'string', description: 'the [core:...] anchor it cites (file + line range)' },
          codeReality: { type: 'string', description: 'what the anchored code actually does — quote the decisive line(s)' },
          mismatchType: { type: 'string', enum: ['fabricated', 'wrong-direction', 'wrong-enum-value', 'wrong-threshold', 'overclaim', 'stale-rename', 'anchor-not-found', 'other'] },
          severity: { type: 'string', enum: ['high', 'medium', 'low'] },
          confidence: { type: 'number', description: '0-1, how sure you are this is a real mismatch' },
        },
      },
    },
  },
}

const VERDICT_SCHEMA = {
  type: 'object',
  additionalProperties: false,
  required: ['isReal', 'reasoning', 'correctedStatement'],
  properties: {
    isReal: { type: 'boolean', description: 'true ONLY if you found hard code evidence the KB assertion is wrong' },
    reasoning: { type: 'string', description: 'cite the exact code line that decides it' },
    correctedStatement: { type: 'string', description: 'if isReal, what the KB should say instead; else empty' },
  },
}

const finderPrompt = (m) => `You are auditing a knowledge-base file against real source code. This is a READ-ONLY audit — do not edit any file. Findings are advisory only; do not update knowledge/core, rules, or skills. Confirmed fixes must be routed through /sync-core or /ground-check after user confirmation.

KB file to audit: ${KB}/${m}.md
Source code root: ${SDK} (local code snapshot; do not trust hardcoded commit/count metadata, inspect the current filesystem)

The KB file makes business-language assertions, each tagged with a source anchor like:
  [core:代码分析 QueryGiftCardForPageStrategy.java topGiftCard/387-418]
  [core:代码分析 RechargeActivityTypeEnum.java 行75-90]

YOUR JOB: for each anchored assertion that makes a CHECKABLE claim about code behavior, open the cited file at the cited lines (use grep/find to locate the file by name under the SDK root, then read the anchored line range) and verify the BUSINESS SEMANTICS match the code. Focus on the highest-risk claim types:
- sort/selection DIRECTION (升序/降序, 取最大/最小, 优先级顺序) — does code actually sort that way?
- ENUM VALUES (subType=1089, cardTypeCode=2, positionCode=4) — does the enum/constant actually equal that?
- NUMERIC THRESHOLDS (金额/天数/次数/档位) — does the code use that number?
- LOGIC CLAIMS ("失败返回错误不降级", "幂等键去重", "先预占再充值") — does the code path actually do this?
- ANCHOR VALIDITY — does the cited file exist and does the cited line range actually contain the cited method/enum?

Do NOT flag:
- assertions about EXTERNAL RPC services (interfaces defined in other jars — having import/usage but no class definition in this repo is EXPECTED and correct)
- business-language paraphrases that are faithful even if not literal
- anything you cannot decisively check against code (report it as checked-but-clear, do not invent a finding)

Be a careful auditor, not a trigger-happy one: only record a finding when the code genuinely contradicts the assertion. Quote the decisive code line in codeReality. Set confidence honestly. Report assertionsChecked = how many anchored assertions you actually opened code for.

Return the structured object.`

const verifierPrompt = (f) => `You are an ADVERSARIAL verifier. A first-pass auditor flagged a possible mismatch between a knowledge-base assertion and the source code. Your DEFAULT assumption is that the auditor is WRONG and the KB is correct. Only overturn that if you find hard code evidence. This is advisory only; do not edit any file, and do not update knowledge/core, rules, or skills.

This is READ-ONLY. Source root: ${SDK}

KB assertion claimed: ${f.claim}
Cited anchor: ${f.anchor}
Auditor says code actually does: ${f.codeReality}
Auditor's mismatch type: ${f.mismatchType}

Independently locate the cited file under the source root (grep/find by filename), read the cited lines AND enough surrounding context to understand the real behavior. Then decide:
- isReal = true ONLY if the code decisively contradicts the KB assertion. Cite the exact line.
- isReal = false if the KB assertion is actually faithful, OR the cited code is about an external RPC, OR you cannot decisively confirm the mismatch (when uncertain, default to false — innocent).

Return the structured object.`

phase('Find')
const found = await parallel(
  MODULES.map((m) => () =>
    agent(finderPrompt(m), { label: `find:${m}`, phase: 'Find', schema: FIND_SCHEMA, agentType: 'Explore' })
  )
)

const cleanResults = found.filter(Boolean)
const totalChecked = cleanResults.reduce((s, r) => s + (r.assertionsChecked || 0), 0)
const allFindings = cleanResults.flatMap((r) => (r.findings || []).map((f) => ({ ...f, module: r.module })))
log(`Find phase done: ${totalChecked} assertions checked across ${cleanResults.length} modules, ${allFindings.length} raw findings flagged`)

phase('Verify')
const verified = await parallel(
  allFindings.map((f) => () =>
    agent(verifierPrompt(f), { label: `verify:${f.module}`, phase: 'Verify', schema: VERDICT_SCHEMA, agentType: 'Explore' })
      .then((v) => ({ ...f, verdict: v }))
  )
)

const checked = verified.filter(Boolean)
const confirmed = checked.filter((f) => f.verdict && f.verdict.isReal)
const dismissed = checked.filter((f) => f.verdict && !f.verdict.isReal)

log(`Verify done: ${confirmed.length} confirmed real, ${dismissed.length} dismissed as false alarms`)

return {
  totalAssertionsChecked: totalChecked,
  modulesAudited: cleanResults.map((r) => r.module),
  rawFindings: allFindings.length,
  confirmed: confirmed.map((f) => ({
    module: f.module, severity: f.severity, mismatchType: f.mismatchType,
    claim: f.claim, anchor: f.anchor, codeReality: f.codeReality,
    reasoning: f.verdict.reasoning, correctedStatement: f.verdict.correctedStatement,
  })),
  dismissedCount: dismissed.length,
}
