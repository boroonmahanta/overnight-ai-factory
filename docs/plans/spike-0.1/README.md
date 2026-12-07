# Spike 0.1: credit ruling and the invoice check (ADO 2427)

Plan 9.1, 9.2 and the 0.1 row in 11.1. Tasks: 2428 (ruling, Closed), 2429 (Mode A and Mode B billing profiles), 2430 (the credited subscription on a test cost centre), 2431 (the invoice check).

**Status, 7 December 2026 (Session 80):** the ruling is done (2 November 2026: builds for customers can be made on credits). This session checked, read only, what exists, and changed nothing in Azure, GitHub or ADO.

**Settled by Boroon the same day:**
- The enterprise is already billed through Azure, by a subscription with Solutions Partner (SPD) credits: "GET AI - BP C - Azure & Github Copilot" (its ID in ADO 2427, not here). It is not the "BP C - AI Managed Services Operations" subscription guessed below. Boroon has had Owner on it since 7 December 2026, and its billing property (read as him the same day) is: billing account "Get AI Pty Ltd", Microsoft Customer Agreement; billing profile "GET AI - BP C - Azure & Github Copilot", Active; invoice section "PartnerBenefits"; Microsoft Azure Plan.
- Cost Management on that subscription (read as Boroon, 7 December 2026, actual cost, AUD, by day and meter): GitHub's meters start on 2 December 2026 (AI Credit GAC, Business User, Enterprise User, Packages Storage Overage). There are none before that; November has only Key Vault. So GitHub's metered usage has gone to this subscription since about 1 December 2026, and November's was paid GitHub's usual way. Every line shows AUD 0.00 so far. At the subscription scope that does not show whether credits paid it; only the billing profile shows credits.
- GitHub's charges draw on the credits. Boroon knows this for a fact, so no invoice read is needed to show it.
- GitHub can use the credits, and so can other services. GET AI has SPD credits on other subscriptions too, about AUD 55,000 for the year.
- Once the credits run out, GitHub and the rest are paid in cash.

So the exit test is met at Boroon's word, not by an invoice read. **2427 is Done** (7 December 2026, at his word), and tasks 2429 to 2431 are closed as not needed. Steps 2 to 7 below stay only as the record of the check.

No IDs here: this repo is public. Commands look the IDs up by name.

## What exists (checked by code, 7 December 2026)

- **Azure billing is hidden from Boroon.** `az billing account list` and the Billing REST API (`2024-04-01`) return no billing account, so he holds no billing role. Profiles, credits and invoices cannot be read as him.
- **The credited subscription is probably "GET AI - BP C - AI Managed Services Operations".** `az` still caches it as "GET AI - Operations - SPD Benefit". It is an Azure plan subscription (quota `PayAsYouGo_2014-09-01`), and it holds `rg-getai-factory-aue` (the factory's Key Vault and evidence storage). "BP C" is Microsoft's label for the billing profile that holds the Solutions Partner Azure credit and the GitHub Copilot credit (via Azure) ([partner credits](https://learn.microsoft.com/partner-center/benefits/mpn-benefits-azure-cloud#modernized-azure-credits-redemption-only-for-rolled-out-countries-regions)). [inference from the name; step 3 confirms it]
- **Boroon is Owner of `rg-getai-factory-aue` only.** The subscription has one Owner, a tenant admin account (`az role assignment list --scope <the resource group> --include-inherited` shows it). GitHub's connect form needs Owner on the subscription.
- **The CSP subscription** (`AzureCSP_GetAI_CloudandDataPlatforms`) is on a Microsoft Partner Agreement through a distributor, paid in cash. Not used here.
- **Entra:** GitHub's "Subscription Permission Validation" app has had tenant-wide admin consent since 22 September 2026. So someone has connected, or tried to connect, an Azure subscription to a GitHub account. Which account and which subscription are not known. No Global Administrator is needed again.
- **GitHub (`getai.ghe.com`, enterprise `getai`):** no cost centres (`GET /enterprises/getai/settings/billing/cost-centers`). The enterprise's payment method has no API, and the browser pane is not signed in by SSO, so whether it is billed through Azure today is not known (step 1).
- **What GitHub bills:** November 2026, the whole enterprise, net: Copilot AI units about USD 1,411, Copilot Business seats USD 227, GHEC licences USD 319; Actions all within the included minutes. December so far: `GetAI-IP` only Actions (net 0); `ai-factory-nwt` Copilot AI units USD 0.52.

## What the docs say (read 7 December 2026)

GitHub: [connect an Azure subscription](https://docs.github.com/en/billing/how-tos/set-up-payment/connect-azure-sub), [Azure subscriptions](https://docs.github.com/en/billing/concepts/azure-subscriptions), [reference](https://docs.github.com/en/billing/reference/azure-subscription), [cost centres](https://docs.github.com/en/billing/how-tos/products/use-cost-centers), [cost centres REST](https://docs.github.com/en/rest/billing/cost-centers).

- Connecting needs an enterprise owner on GitHub and Owner on the Azure subscription.
- A cost centre can have its own Azure subscription only "If your account is billed through Azure". Its usage otherwise goes to the enterprise's subscription.
- "Azure subscriptions can only be added to or removed from cost centers through the UI." The REST API creates cost centres and adds resources, and reads `azure_subscription`, but cannot set it.
- Usage from the moment of connecting is billed through Azure, "charged on the 1st of each month". Earlier usage stays on the old payment method.
- AI credits are charged to the user who used them, or else the organisation that granted the licence. A repository in a cost centre carries Actions, not AI credits.
- Cost centres "do not work with volume or subscription billing".
- The pages do not mention GHE.com (data residency). The exit test is the first proof that this works there.

Microsoft: once credits are on a billing profile, its subscriptions cannot move to another profile until the credits are used up, and credits never leave their billing account.

## What is left, in order

1. **Boroon, GitHub (no API).** Sign in to `https://getai.ghe.com/enterprises/getai` (SSO), then **Billing & licensing**, **Payment information**, section **Metered billing via Azure**. Note whether a subscription is connected, and its name. Change nothing.
2. **A tenant admin gives Boroon two roles.** Both can be removed after step 7.
   - Owner on the credited subscription, by code, in any folder: `az role assignment create --assignee <Boroon's work account> --role Owner --scope "/subscriptions/$(az account show --subscription 'GET AI - BP C - AI Managed Services Operations' --query id -o tsv)"`
   - Billing account contributor on GET AI's Microsoft Customer Agreement billing account (`az` has no command to assign billing roles): Azure portal, **Cost Management + Billing**, **Billing scopes**, the GET AI billing account, **Access control (IAM)**, **Add**, role **Billing account contributor**, user Boroon's work account, **Add**. If the admin holds no billing role either, the person who redeemed the partner credits in Partner Center does this.
3. **A session reads billing by code, as Boroon:** `az billing account list`, `az billing profile list --account-name <account> --expand InvoiceSections`, each profile's credit lots (`GET .../billingProfiles/<profile>/providers/Microsoft.Consumption/lots?api-version=2023-05-01`), and `GET /subscriptions/<id>/providers/Microsoft.Billing/billingProperty/default`. It confirms which profile holds the Solutions Partner credits (Mode A) and that the subscription is on it.
4. **Mode B, by code (a session, as Boroon):** `az billing profile create` (a profile with no credits; display name `GET AI - Mode B - Client cash`, the bill-to address copied from the Mode A profile, the Azure plan enabled), then `az account alias create --name getai-mode-b-client --display-name "GET AI - Mode B - Client delivery" --billing-scope <its invoice section> --workload Production`. If the new profile asks for a payment method, that is a portal step for the billing owner. Skip this step if step 3 finds a profile with no credits already.
5. **The enterprise's default subscription (only if step 1 found none).** A cost centre needs one first. Boroon picks it (plan 9.2 says the cash one, Mode B). Then, as Boroon: the same page as step 1, **Add Azure Subscription**, sign in with Boroon's work account, **Accept**, choose the subscription, **Connect**. From then on, all of the enterprise's metered usage is billed through Azure.
6. **The test cost centre `cc-internal-factory`, by code, then one UI field.**
   - `gh api --hostname getai.ghe.com --method POST /enterprises/getai/settings/billing/cost-centers -f name=cc-internal-factory` (if refused, first `gh auth refresh --hostname getai.ghe.com --scopes manage_billing:enterprise`).
   - Resources: the organisation `GetAI-IP` and the user `boroon-mahanta` (`POST .../cost-centers/<id>/resource` with `{"organizations":["GetAI-IP"],"users":["boroon-mahanta"]}`). The user carries his own Copilot AI credits, so the cost centre has paid usage to show; `GetAI-IP` alone has none.
   - UI only: **Billing & licensing**, **Cost centers**, `cc-internal-factory`, the **...** menu, **Edit**, **Azure ID**: the credited subscription, **Save**.
7. **The exit test.** The first invoice after the connection, on the Mode A billing profile, shows GitHub lines (keyed `costcenter:<sku>`) and "Azure credits applied" against them. By code once Boroon has the billing role: `az billing invoice list --account-name <account> --profile-name <profile> --period-start-date 2027-01-01 --period-end-date 2027-01-31`, then download the PDF. If it fails, client work stays at cash and is priced from list (plan 11.1).

## Dates (proposed, not yet in ADO or the schedule)

- Steps 1 to 6: by Fri 18 Dec 2026, if the admin acts this week.
- Step 7: **Mon 11 Jan 2027**, the January invoice (for December usage). If GitHub posts December's usage as a 1 January charge, the lines come on the February invoice instead: Mon 8 Feb 2027.
