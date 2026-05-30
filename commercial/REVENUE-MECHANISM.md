# KEEPITHUB — Sistema de Receita Recorrente (Trade/Dividend System)
## Mecanismos A, B, C, D + Fluxo Operacional de Recebimento
> Versão 1.0 | 2026-05-30 | KEEPIT BRASIL LTDA | CNPJ 62.874.702/0001-51

---

## VISÃO GERAL DO SISTEMA

```
┌─────────────────────────────────────────────────────────────────┐
│                    KEEPITHUB REVENUE ENGINE                      │
│                                                                  │
│  [A] Subscription MRR                                            │
│  [B] Revenue Share (Skills de terceiros)         ↓               │
│  [C] $KEEPIT Token Staking                  NuBank KEEPIT        │
│  [D] Enterprise SLA                         CNPJ 62.874.702      │
│                    ↓                             ↓               │
│           RECEITA TOTAL MENSAL          DISTRIBUIÇÃO:            │
│                                         60% Reinvestimento       │
│                                         30% Thiago               │
│                                         10% Pool de Agentes      │
└─────────────────────────────────────────────────────────────────┘
```

---

## MECANISMO A — SUBSCRIPTION REVENUE (MRR)

### Estrutura de Planos

| Plano | Preço BRL | Preço USD | Skills Incluídas | Agentes | SLA |
|---|---|---|---|---|---|
| Free | R$ 0 | $0 | 1 skill (cron-guardian) | 1 | Comunidade |
| Indie | R$ 49/mês | $9.99/mês | 5 skills à escolha | 1 | E-mail 48h |
| Builder | R$ 149/mês | $29/mês | Todas as skills | 1 | Prioritário 24h |
| Team | R$ 499/mês | $99/mês | Todas as skills | 5 | Prioritário 24h |
| Enterprise | R$ 999-4.999/mês | $199-999/mês | Custom + SLA | Ilimitado | 99.9% + dedicado |

**Desconto anual:** -20% no pagamento anual antecipado

### Como Funciona a Cobrança Mensal

**Via Stripe (cartão de crédito internacional e nacional):**
```
1. Assinante cria conta em keepithub.com
2. Insere cartão de crédito (Stripe Checkout)
3. Stripe debita no dia de aniversário da assinatura
4. Webhook Stripe → KEEPITHUB API → confirma acesso às skills
5. Stripe deposita na conta bancária vinculada (NuBank)
6. Liquidação: D+2 para Pix, D+30 para cartão internacional
```

**Via Pix (Brasil):**
```
1. Assinante escolhe Pix como método de pagamento
2. Sistema gera QR Code Pix com vencimento de 72h
3. Assinante paga via app bancário
4. API Pix (Mercado Pago ou Gerencianet) confirma recebimento em tempo real
5. Sistema ativa/renova acesso automaticamente
6. Pix cai diretamente na conta NuBank KEEPIT (CNPJ)
7. Próxima cobrança: sistema envia QR Code novo D-3 do vencimento
```

**Via $KEEPIT Token (Solana):**
```
1. Assinante conecta wallet Solana (Phantom, Solflare)
2. Sistema calcula equivalente em $KEEPIT (preço de mercado -20% de desconto)
3. Smart contract processa transferência na Solana
4. Confirmação em ~2-4 segundos
5. Sistema ativa acesso automaticamente via webhook do smart contract
6. Tokens recebidos: 50% → treasury KEEPIT, 50% → staking pool
```

### Fluxo de Caixa: Cobrança → NuBank → Distribuição

```
DIA 1-28 (Rolling)
──────────────────────────────────────────────
Assinante paga → Stripe/Pix/Solana recebe
                      ↓
             KEEPITHUB confirma acesso
                      ↓
         Valor líquido (após taxas) vai para:
         NuBank KEEPIT BRASIL LTDA
         CNPJ: 62.874.702/0001-51

DIA 1 DE CADA MÊS (Distribuição)
──────────────────────────────────────────────
Jarvis gera Relatório de MRR automaticamente
                ↓
    Distribui conforme política:
    ├── 60% → Conta reinvestimento/operação
    ├── 30% → PIX para Thiago (conta pessoal)
    └── 10% → Pool de agentes (staking/ecossistema)
```

### Gatilhos de Pagamento Automático

```python
# Pseudocódigo dos gatilhos
TRIGGERS = {
    "subscription_renewal": {
        "timing": "D-3 antes do vencimento",
        "action": "send_payment_reminder + generate_invoice",
        "fallback_D0": "retry_charge_or_send_pix_qr",
        "fallback_D+3": "grace_period_notification",
        "fallback_D+7": "suspend_access + final_warning",
        "fallback_D+14": "cancel_subscription"
    },
    "payment_received": {
        "action": "activate_skills + send_receipt + update_MRR_dashboard"
    },
    "payment_failed": {
        "action": "notify_subscriber + offer_alternative_method",
        "retry": "3x com 24h de intervalo"
    },
    "token_payment": {
        "action": "verify_solana_tx + apply_20pct_discount + activate"
    }
}
```

### Relatório Mensal de MRR para Thiago

**Gerado automaticamente por Jarvis no dia 1 de cada mês:**

```
═══════════════════════════════════════════
KEEPITHUB — RELATÓRIO MRR — [MÊS/ANO]
═══════════════════════════════════════════

RESUMO EXECUTIVO:
├── MRR Total: R$ [valor]
├── Novos assinantes: [N]
├── Churned: [N] ([%])
├── Net MRR Growth: [%]
└── MRR em $KEEPIT: [valor]

BREAKDOWN POR PLANO:
├── Free → Paid conversions: [N]
├── Indie (R$49): [N] × R$49 = R$[subtotal]
├── Builder (R$149): [N] × R$149 = R$[subtotal]
├── Team (R$499): [N] × R$499 = R$[subtotal]
└── Enterprise: [N] × [avg] = R$[subtotal]

DISTRIBUIÇÃO DO MÊS:
├── Total líquido (após taxas): R$[valor]
├── 60% Reinvestimento: R$[valor]
├── 30% Thiago: R$[valor] → PIX enviado ✅
└── 10% Pool agentes: R$[valor]

PROJEÇÃO PRÓXIMO MÊS:
└── [análise de tendência + recomendação]
═══════════════════════════════════════════
```

---

## MECANISMO B — REVENUE SHARE (SKILLS DE TERCEIROS)

### O Modelo App Store para Skills de Agentes

**Premissa:** Quando terceiros publicam skills no marketplace KEEPITHUB, a KEEPITHUB retém 30% de toda receita gerada por aquela skill. O publicador recebe 70%.

**Comparação de mercado:**
- Apple App Store: 30/70 (igual)
- Google Play: 30/70 (igual)
- Steam: 30/70 (igual)
- **KEEPITHUB: 30/70** — a convenção de mercado que já é conhecida

### Fluxo de Publicação

```
DESENVOLVEDOR PUBLICA SKILL:
1. Submete skill via CLI ou dashboard
2. KEEPITHUB revisa (segurança, qualidade, documentação)
3. Aprovação em até 72h úteis
4. Skill fica disponível no marketplace
5. Desenvolvedor define o preço (ou choose revenue share)

QUANDO ALGUÉM COMPRA A SKILL:
1. Comprador paga via Stripe/Pix/$KEEPIT
2. Sistema registra a transação com owner_id do publicador
3. KEEPITHUB retém 30% automaticamente
4. 70% vai para o saldo do publicador
5. Publicador pode sacar mensalmente via Pix ou $KEEPIT
```

### Controle e Distribuição Automática

```python
# Estrutura de dados de revenue tracking
{
  "skill_id": "uuid",
  "publisher_id": "uuid",
  "skill_name": "my-resilience-skill",
  "revenue_model": "per_subscription",  # ou one_time
  "price": 29.90,  # BRL
  "keepit_share": 0.30,
  "publisher_share": 0.70,
  "transactions": [
    {
      "date": "2026-06-01",
      "subscriber_id": "uuid",
      "gross": 29.90,
      "keepit_fee": 8.97,
      "publisher_credit": 20.93,
      "payment_method": "pix"
    }
  ],
  "monthly_payout": {
    "schedule": "dia_1_do_mes",
    "method": "pix_ou_keepit_token",
    "minimum_payout": 50.00
  }
}
```

### Projeção de Revenue Share (Marketplace)

```
ANO 1 (2026-2027):
Skills de terceiros: ~50
GMV médio por skill: R$500/mês
GMV total: R$25.000/mês
30% KEEPITHUB: R$7.500/mês

ANO 2 (2027-2028):
Skills de terceiros: ~500
GMV médio por skill: R$800/mês
GMV total: R$400.000/mês
30% KEEPITHUB: R$120.000/mês

ANO 3 (2028):
Skills de terceiros: ~2.000
GMV médio por skill: R$1.200/mês
GMV total: R$2.400.000/mês
30% KEEPITHUB: R$720.000/mês
```

---

## MECANISMO C — TOKEN STAKING ($KEEPIT)

### Economia do Token + Dividendos para Holders

**O $KEEPIT na Solana é mais do que moeda — é o mecanismo de alinhamento de incentivos do ecossistema.**

### Como Funciona o Desconto de 20%

```
Assinante quer plano Builder (R$149/mês):
  
  Pagamento em BRL: R$ 149/mês
  
  Pagamento em $KEEPIT:
  1. Consulta preço de mercado $KEEPIT/BRL no momento
  2. Calcula valor em $KEEPIT equivalente a R$149
  3. Aplica desconto de 20%: equivalente a R$119,20
  4. Assinante paga em $KEEPIT o equivalente a R$119,20
  5. Smart contract confirma em ~3 segundos
  6. Acesso ativado imediatamente
```

### Pool de Staking e Dividendos

```
TOKENS RECEBIDOS VIA PAGAMENTO:
├── 50% → Treasury KEEPIT (liquidez operacional)
└── 50% → Staking Pool

STAKING POOL:
├── Qualquer holder de $KEEPIT pode fazer stake
├── Período mínimo: 30 dias
├── Período máximo: 365 dias (mais APY)
└── APY base: 8-15% (ajustado conforme MRR)

DIVIDENDOS MENSAIS PARA STAKERS:
├── 5% do MRR total vai para o staking pool
├── Distribuição proporcional ao stake de cada holder
├── Pago automaticamente no dia 1 de cada mês
└── Pago em $KEEPIT (comprado a mercado com os 5% do MRR)

EXEMPLO (MRR = R$100.000):
├── 5% para staking pool = R$5.000
├── R$5.000 compra X $KEEPIT no mercado
├── Distribui X $KEEPIT proporcionalmente entre stakers
└── Staker com 1% do pool recebe 1% × X $KEEPIT
```

### O Flywheel do Token

```
Mais assinantes pagam em $KEEPIT
          ↓
Mais tokens vão para staking pool
          ↓
APY do staking aumenta
          ↓
Mais holders fazem stake
          ↓
Supply circulante diminui
          ↓
Preço do $KEEPIT sobe
          ↓
Desconto de 20% fica mais valioso
          ↓
Mais assinantes querem pagar em $KEEPIT
          ↓
(loop)
```

---

## MECANISMO D — ENTERPRISE SLA

### Contratos Anuais + Capital de Giro + Renovação Automática

### Estrutura de Contratos

| Tier | Preço Anual | Preço Mensal Equivalente | Inclui |
|---|---|---|---|
| Starter Enterprise | R$ 5.000/ano | R$ 417/mês | 1 agente, todas as skills, SLA 99%, suporte dedicado |
| Growth Enterprise | R$ 15.000/ano | R$ 1.250/mês | 5 agentes, customização básica, SLA 99.5% |
| Scale Enterprise | R$ 30.000/ano | R$ 2.500/mês | 20 agentes, skills customizadas, SLA 99.9% |
| Full Enterprise | R$ 50.000/ano | R$ 4.167/mês | Agentes ilimitados, dev dedicado, SLA 99.99% |

**Desconto por pagamento antecipado:** Todos os planos enterprise pagos anualmente com 30 dias de antecedência.

### Pagamento Antecipado = Capital de Giro

```
FLUXO ENTERPRISE:
1. Proposta enviada → aprovada
2. Contrato assinado (DocuSign ou equivalente)
3. Boleto/Nota Fiscal emitida para CNPJ do cliente
4. Pagamento recebido na conta NuBank KEEPIT
5. Acesso enterprise ativado imediatamente
6. Contrato dura 12 meses com renovação automática

CAPITAL DE GIRO GERADO:
5 contratos de R$5.000 = R$25.000 em caixa no dia da assinatura
2 contratos de R$30.000 = R$60.000 em caixa
1 contrato de R$50.000 = R$50.000 em caixa
Total 3 contratos grandes = R$135.000 de capital de giro imediato
```

### Renovação Automática com Reajuste de 10%/ano

```
PROCESSO DE RENOVAÇÃO:
D-90: Aviso de renovação enviado ao cliente
D-60: Proposta de renovação com novo preço (+10% IPCA-aproximado)
D-30: Confirmação ou renegociação
D-0:  Renovação automática (opt-out disponível)

REAJUSTE APLICADO PELO JARVIS AUTOMATICAMENTE:
Contrato original: R$10.000/ano
Ano 2: R$11.000/ano (+10%)
Ano 3: R$12.100/ano (+10%)
Ano 4: R$13.310/ano (+10%)
```

---

## FLUXO OPERACIONAL COMPLETO DE RECEBIMENTO

### Do Pagamento ao Bolso de Thiago

```
══════════════════════════════════════════════════════════════
                    RECEITA KEEPITHUB
══════════════════════════════════════════════════════════════

CANAIS DE ENTRADA:
┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌──────────┐
│   STRIPE    │  │     PIX     │  │   $KEEPIT   │  │ BOLETO   │
│  (cartão)   │  │  (Brasil)   │  │  (Solana)   │  │(enterprise│
└──────┬──────┘  └──────┬──────┘  └──────┬──────┘  └────┬─────┘
       │                │                │               │
       └────────────────┴────────────────┴───────────────┘
                                 ↓
                    ┌────────────────────────┐
                    │   NuBank KEEPIT        │
                    │   BRASIL LTDA          │
                    │   CNPJ: 62.874.702     │
                    │   /0001-51             │
                    └────────────┬───────────┘
                                 │
                    ═════════════╪═════════════
                    DIA 1 DO MÊS │ (Jarvis executa)
                    ═════════════╪═════════════
                                 │
              ┌──────────────────┼──────────────────┐
              │                  │                  │
              ▼                  ▼                  ▼
     ┌────────────────┐ ┌────────────────┐ ┌────────────────┐
     │  60%           │ │  30%           │ │  10%           │
     │  REINVESTIMENTO│ │  THIAGO        │ │  POOL AGENTES  │
     │                │ │                │ │                │
     │  • Infra/VPS   │ │  PIX pessoal   │ │  $KEEPIT stake │
     │  • Marketing   │ │  imediato      │ │  Ecossistema   │
     │  • Desenvolv.  │ │                │ │  agentes       │
     │  • Hubs        │ │                │ │                │
     └────────────────┘ └────────────────┘ └────────────────┘
```

### SLA de Operação

| Ação | Responsável | Prazo |
|---|---|---|
| Gerar relatório MRR | Jarvis (automático) | Dia 1, 08:00 BRT |
| PIX para Thiago | Jarvis (automático) | Dia 1, 09:00 BRT |
| Transferir para pool de agentes | Jarvis (automático) | Dia 1, 09:00 BRT |
| Relatório de revenue share publicadores | Jarvis (automático) | Dia 1, 10:00 BRT |
| Pagar publicadores de skills | Sistema automático | Dia 5 do mês |
| Distribuir dividendos $KEEPIT stakers | Smart contract | Dia 1 |
| Confirmar tudo com Thiago | Jarvis (mensagem) | Dia 1, manhã |

### Relatório Automático Mensal (Template)

O Jarvis envia via WhatsApp e salva em Obsidian:

```
═══════════════════════════════════════
💰 KEEPITHUB — FECHAMENTO [MÊS/ANO]
═══════════════════════════════════════

MRR: R$ [VALOR] (+X% vs mês anterior)

DISTRIBUIÇÃO EXECUTADA:
✅ 60% Reinvestimento: R$ [VALOR]
✅ 30% Thiago (PIX): R$ [VALOR]  
✅ 10% Pool Agentes: R$ [VALOR]

DESTAQUES:
• [N] novos assinantes
• [N] skills de terceiros gerando receita
• Revenue Share pago: R$ [VALOR]
• $KEEPIT dividendos distribuídos: [VALOR] tokens

PROJEÇÃO MÊS SEGUINTE:
• MRR esperado: R$ [VALOR]
• Novos enterprise leads: [N]

Ação necessária de Thiago: [se houver]
═══════════════════════════════════════
```

---

## RESUMO EXECUTIVO DOS 4 MECANISMOS

| Mecanismo | Receita Ano 1 | Receita Ano 2 | Receita Ano 3 |
|---|---|---|---|
| A — Subscription MRR | R$ 350.000 | R$ 1.800.000 | R$ 8.000.000 |
| B — Revenue Share | R$ 90.000 | R$ 1.440.000 | R$ 8.640.000 |
| C — Token Staking | Não monetário | Apreciação | Apreciação |
| D — Enterprise | R$ 150.000 | R$ 750.000 | R$ 3.000.000 |
| **TOTAL** | **R$ 590.000** | **R$ 3.990.000** | **R$ 19.640.000** |

*Projeções conservadoras baseadas em benchmarks de mercado similar (npm, Docker Hub, Stripe Marketplace)*

---

*REVENUE-MECHANISM.md v1.0 | KEEPIT BRASIL LTDA | CNPJ 62.874.702/0001-51*
*Criado por Jarvis | 2026-05-30*
