#!/usr/bin/env bash
# Shared PRD technical-term scanner.
# Prints grouped hits to stdout; empty stdout means pass.

normalize_prd_text() {
  local text="$1"
  printf '%s' "$text" | python3 -c '
from __future__ import annotations

import sys
import unicodedata

text = unicodedata.normalize("NFKC", sys.stdin.read())
hidden = {"\u200b", "\u200c", "\u200d", "\u200e", "\u200f", "\u2060", "\ufeff"}
sys.stdout.write("".join(ch for ch in text if ch not in hidden))
'
}

scan_prd_tech_terms() {
  local body="$1"
  local term_hits=""
  local hits=""

  # Normalize Unicode before matching so full-width ASCII and invisible control
  # characters cannot hide technical identifiers from grep-based signatures.
  body="$(normalize_prd_text "$body")"

  add_scan() {
    local label="$1"
    local pattern="$2"
    hits="$(printf '%s\n' "$body" | LC_ALL=C grep -nE "$pattern" || true)"
    if [ -n "$hits" ]; then
      term_hits="${term_hits}\n❌ ${label}:\n${hits}"
    fi
  }

  add_infra_scan() {
    local non_mq_hits=""
    local mq_hits=""
    non_mq_hits="$(printf '%s\n' "$body" | LC_ALL=C grep -nE '\b(JSF|RPC|HTTP|HTTPS|JMQ|SQL|MySQL|Redis|JimDB|DUCC|LAF|Quartz|Kafka|Dubbo|JSON|REST|GraphQL|Nginx|ElasticSearch)\b' || true)"
    mq_hits="$(printf '%s\n' "$body" | LC_ALL=C grep -nE '\bMQ\b' | LC_ALL=C grep -v '科技MQ' || true)"
    hits="${non_mq_hits}"
    if [ -n "$mq_hits" ]; then
      if [ -n "$hits" ]; then
        hits="${hits}\n${mq_hits}"
      else
        hits="$mq_hits"
      fi
    fi
    if [ -n "$hits" ]; then
      term_hits="${term_hits}\n❌ 协议/中间件/配置中心名称:\n${hits}"
    fi
  }

  # Java class/interface names, including common domain object suffixes that
  # don't necessarily end with Service/Strategy/etc.
  add_scan "Java类名/方法名" '[A-Z][a-z]+[A-Za-z]*(Service|Strategy|Controller|Mapper|Handler|Impl|Factory|DAO|Enum|Info|Query|Order|Account|Record|Config|Card|Balance|Fund|Recharge|Gift|Request|Response|DTO|VO)\b'
  add_scan "Java DO对象" '[A-Z][a-z]+[A-Za-z]*DO\b'
  add_scan "lowerCamel方法/英文技术标识" '(调用|返回|读取|写入|透传|传入|出参|入参|字段|参数|接口|方法|服务)[^A-Za-z0-9]{0,30}\b[a-z][A-Za-z0-9]*[A-Z][A-Za-z0-9]*\b|\b[a-z][A-Za-z0-9]*[A-Z][A-Za-z0-9]*[[:space:]]*\('
  add_scan "snake_case字段/英文技术标识" '(调用|返回|读取|写入|透传|传入|出参|入参|字段|参数|接口|方法|服务|配置)[^A-Za-z0-9_]{0,30}\b[a-z][a-z0-9]*(_[a-z0-9]+)+\b|\b[a-z][a-z0-9]*(_[a-z0-9]+)+\b'
  add_scan "HTTP状态码" '(HTTP|http|状态码|status)[[:space:]:：]*[0-9]{3}\b|\bHTTP [0-9]{3}\b'
  add_scan "数据库表名" '\b[a-z][a-z0-9_]*_(order|account|record|log|config|info|detail|item|stock|rule|status|history|relation|card|recharge|gift|balance|fund|settle|flow|task|event|message|coupon|activity|user)(_[a-z0-9]+)*\b'
  add_scan "接口路径" '/(api|rpc)(/|$)[A-Za-z0-9_/{}/?.=&:%-]*|/v[0-9]+/[A-Za-z0-9_/{}/?.=&:%-]*|(接口|路径|调用|请求)[^[:space:]]{0,20}/(api|rpc|v[0-9]+|[a-z][A-Za-z0-9_-]*)/[A-Za-z0-9_/{}/?.=&:%-]*'
  add_scan "HTTP方法" '(\bHTTP[[:space:]]*)?(GET|POST|PUT|DELETE|PATCH)[[:space:]]+/(api|rpc|v[0-9]+/|[a-z][A-Za-z0-9_-]*/)|请求方式[：:[:space:]]*(GET|POST|PUT|DELETE|PATCH)\b'
  add_scan "卡平台禁止类名/方法名" '\b(BrandCardSumInfo|RechargeActivityTypeEnum|IGiftCardQueryService|queryVirtualCard|selectVirtualCard)\b'
  add_scan "接口协议细节(Java类型声明)" '\b(String|Integer|Long|BigDecimal|Boolean|List<|Map<)[[:space:]]+[a-z]'
  add_scan "业务去重研发实现细节" '(幂等|幂等键|幂等号|防重字段|防重key|去重key|去重表|分布式锁|唯一键|pin[[:space:]]*\+|uuid|rfId|bizScene(Code)?|request_idempotent|RequestIdempotent|idempotent|Idempotent)'
  add_scan "接口字段/英文标识" '\b(pin|uuid|userPin|userId|memberId|vendorId|venderId|brandType|cardType|subType|subTypeId|giftCardId|cardId|rechargeId|settleId|activityId|skuId|batchId|couponId|partnerId|sourceId|channelId|ruleId|configId|orderId|orderNo|requestId|requestNo|serialNo|traceId|bizId|appName|rfId|bizScene(Code)?|sceneCode|businessType|positionCode|newUserParam|submemberinfo|needRechargeUrl|propertyVoGroupList|showIcon|logoUrl|brandPicUrl|cardNo|accountId|customerId|tenantId|PropertyVO|claim|revoke)\b|`[^`]*(pin|uuid|userPin|userId|memberId|vendorId|venderId|brandType|cardType|subType|subTypeId|giftCardId|cardId|rechargeId|settleId|activityId|skuId|batchId|couponId|partnerId|sourceId|channelId|ruleId|configId|orderId|orderNo|requestId|requestNo|serialNo|traceId|bizId|appName|rfId|bizScene(Code)?|sceneCode|businessType|positionCode|newUserParam|submemberinfo|needRechargeUrl|propertyVoGroupList|showIcon|logoUrl|brandPicUrl|cardNo|accountId|customerId|tenantId|PropertyVO|claim|revoke)[^`]*`'
  add_infra_scan

  printf '%b' "$term_hits"
}
