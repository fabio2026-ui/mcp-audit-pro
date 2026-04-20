# MCP Audit Pro - Stripe Configuration

**Updated**: 2026-04-14
**Status**: ✅ LIVE - Accepting payments

---

## Payment Links

| Plan | Price | Link | Status |
|------|-------|------|--------|
| Starter Audit | $49 | https://buy.stripe.com/eVq9AT8FA4AW4P35s8gQE0z | ✅ Active |
| Professional Audit | $149 | https://buy.stripe.com/00w00j4pk9Vg95jbQwgQE0y | ✅ Active |
| Enterprise | Custom | Contact via email | N/A |

---

## Stripe Products & Prices

### Starter ($49)
- Product ID: `prod_UKTSXrg1dXo40b`
- Price ID: `price_1TLoVnDRLWt3rKvbddCdpLIb`
- Payment Link: `plink_1TLoW1DRLWt3rKvbdACX9JHw`

### Professional ($149)
- Product ID: `prod_UKTSZsDuf6WsRF`
- Price ID: `price_1TLoVnDRLWt3rKvbYlDyMGhF`
- Payment Link: `plink_1TLoW1DRLWt3rKvbkx9ZCQhI`

---

## Payment Flow

1. User clicks "Get Started" (Starter) or "Buy Now" (Professional)
2. Redirected to Stripe Checkout via Payment Link
3. Customer enters payment details
4. On success, redirected to thank-you page
5. Payment notification sent to webhook (if configured)

---

## Revenue Tracking

Net revenue per sale:
- Starter: $49 - Stripe fees (~$1.50) = ~$47.50
- Professional: $149 - Stripe fees (~$4.50) = ~$144.50

---

## Deployment Status

- ✅ Landing page updated with Stripe links
- ✅ Payment buttons connected
- ✅ Thank-you page created
- ✅ GitHub Pages deployed (commit: 37a91a7)
