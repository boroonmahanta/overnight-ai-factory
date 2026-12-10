# The 2552 guard: "Factory State Movers" and the process rules

ADO 2552, Session 84, 10 December 2026. Made and tested by REST as the owner's own account, from the laptop, from 04:20 to 04:27 UTC. The IDs (the group's descriptor and identity ID, the two rule IDs, the scratch story) are in a comment on ADO 2552, not here, as this repo is public.

**Result: the guard works on the ADO side.** A person outside the group can no longer move a factory User Story or Bug into the nine night and delivery states, by REST or the portal; everything else still works for them. The Azure Boards app test (a `Fixes AB#` merge) is not done here: it needs the owner's portal steps on Mon 14 Dec (2552's acceptance criteria).

## What was made

| Thing | Where | Read back |
|---|---|---|
| Group **"Factory State Movers"**, description "Only these may move factory stories into night and delivery states (2552, plan 5.11)" | project `getai-overnight-ai-factory` (a project-level ADO group, origin `vsts`) | `[getai-overnight-ai-factory]\Factory State Movers`, 2 members |
| Members: the service principal `getai-factory-orchestrator`, and the owner's own account | the group | both listed by the Graph memberships API |
| Rule **`guard-factory-states`** on `FactoryBuilds.UserStory` | process "Factory Builds" | enabled; 1 custom rule on the type (109 in all) |
| Rule **`guard-factory-states`** on `FactoryBuilds.Bug` | process "Factory Builds" | enabled; 1 custom rule on the type (137 in all) |
| Scratch User Story "Scratch: guard test (2552)", no tags | the project | ends in Removed |

Each rule: when the current user is not a member of "Factory State Movers", restrict the transition to Queued, Building, Testing, Awaiting review, Awaiting business, Integrated, UAT Ready, In UAT and Done. No other process, type or rule was changed. Before this, no process in the organisation had a custom rule.

## Not 18 rules: one per type

The brief expected one rule per state per type. **ADO refuses that:** a second rule with the same membership condition was refused with

> VS1640113: It is not allowed to have multiple rules with the same action type using the same conditions. The rules ['guard-Queued', 'guard-Building'] have the action type '(ProhibitedValues, 00000000-0000-0000-0000-000000000000, <group id>)' using the same conditions.

Inside ADO the action is one list of prohibited values per group. So each type has **one rule with nine actions**, named `guard-factory-states`. The REST API accepts nine actions on a membership rule, though Learn says the portal allows one; the portal shows all nine (below).

## The API shapes that worked

All as the owner, with a token for `499b84ac-1321-427f-aa17-267ca6975798`.

- **Project scope:** `GET https://vssps.dev.azure.com/getai/_apis/graph/descriptors/{projectId}?api-version=7.1-preview.1` gives an `scp.` descriptor. (It does not encode the project ID, and `graph/scopes/{it}` returns 404, but `graph/groups?scopeDescriptor=` with it lists the project's groups, so it is right.)
- **Group:** `POST https://vssps.dev.azure.com/getai/_apis/graph/groups?scopeDescriptor={scp}&api-version=7.1-preview.1` with `{"displayName","description"}`: HTTP 201, a `vssgp.` descriptor and an `originId`.
- **Member:** `PUT https://vssps.dev.azure.com/getai/_apis/graph/memberships/{memberDescriptor}/{groupDescriptor}?api-version=7.1-preview.1`: HTTP 201. **It needs a body** (an empty one is fine); with none, the front end answers HTTP 411 "Length Required". The orchestrator's descriptor is `aadsp.`, a person's `aad.`.
- **The group value in a rule is the group's identity ID** (Graph `originId`, the same as `_apis/identities?subjectDescriptors=` gives as `id`). The server echoes it unchanged.
- **Rule:**
  ```json
  POST https://dev.azure.com/getai/_apis/work/processes/{processId}/workItemTypes/{witRefName}/rules?api-version=7.1
  {"name": "guard-factory-states",
   "conditions": [{"conditionType": "whenCurrentUserIsNotMemberOfGroup", "field": null, "value": "<group identity ID>"}],
   "actions": [{"actionType": "disallowValue", "targetField": "System.State", "value": "Queued"}, "... one per state ..."],
   "isDisabled": false}
  ```
  Changed with `PUT .../rules/{ruleId}?api-version=7.1` and the whole rule. The rules were made disabled first, read back, then enabled together just before the tests, so the owner was outside the group for under a minute while the rules were live.
- **`disallowValue` on `System.State` is the portal's "Restrict the transition to state".** Read only in the portal (Organization settings, Process, Factory Builds, User Story, Rules): the rule shows "When: Current user is not member of group ... `[getai-overnight-ai-factory]\Factory State Movers`" and nine "Then: Restrict the transition to state ..." lines, one per state. Nothing was saved there.

## Tests (scratch User Story, as the owner)

Every state write read the item first and sent a JSON Patch `test` on `/rev`. Times are UTC.

| Step | When | What | Result |
|---|---|---|---|
| set-up | 04:21, no rule yet | New to Building | HTTP 200 |
| rules on | 04:23:37 | both rules enabled | HTTP 200 each |
| **(a)** | 04:23:39, not a member | Building to Testing | **Refused, HTTP 400** `RuleValidationException`: "The field 'State' contains the value 'Testing' that is not in the list of supported values" (`fieldStatusFlags` `invalidListValue`). Refused at once: no wait for the rule to take effect |
| **(c)** | 04:23:48, not a member, story in Building | edit the title | **Allowed, HTTP 200.** The rule stops moves into a state, not edits to a story already in one |
| **(b)** | 04:23:57 to 04:23:58, not a member | Building to Needs rework, then to Refining | **Allowed, HTTP 200 each** |
| (a) again | 04:23:59, not a member | Refining to Done | Refused, HTTP 400, the same error for 'Done' |
| member added | 04:24:23 | the owner added to the group | HTTP 201; read back, 2 members |
| **(d)** | 04:24:25, a member | Refining to Building | Refused, HTTP 400, the same error for 'Building': membership is cached |
| **(d)** retry | 04:25:44, a member | Refining to Building, retried once a minute | **Allowed, HTTP 200**, on the first retry, about 80 seconds after the add |
| end | 04:26:30 | Building to Removed | HTTP 200 (Removed is not guarded) |

The owner was outside the group with the rules live from 04:23:37 to 04:25:44, about 2 minutes. The story's history (7 revisions) matches the table. Its title still carries test (c)'s edit; it is in Removed.

## Findings

1. **One membership rule per group per type** (VS1640113). Every state to guard goes in the same rule as one more action. To guard another state later, add an action to `guard-factory-states`; do not make a second rule.
2. **The refusal is immediate** for someone outside the group (no cache delay), and it is the same error ADO gives for a state that does not exist: "not in the list of supported values". The orchestrator should treat HTTP 400 `RuleValidationException` with `invalidListValue` on `System.State` as "not allowed into that state", and write a note rather than retry.
3. **Adding a member is not immediate.** Group membership is cached for rule checks: a move 2 seconds after the add was still refused, and one about 80 seconds after it went through. So when the orchestrator's identity or a person is added, allow for the cache before testing.
4. **Edits to a story already in a guarded state still work** for everyone (test c). So a second engineer can still edit a story's fields, comment on it and move it back out to an unguarded state (Refining, Needs rework, New, Ready to build, Prod Ready, Removed).
5. **The unguarded states are the human ones, on purpose.** Plan 5.11's table has a human set New to Refining, Refining to Ready to build, Awaiting business to Ready to build, In UAT to Prod Ready (the client's UAT sign-off, the approval to deploy to production) and, with the orchestrator, Needs rework. Guarding them would stop that person unless they were in the group, so they stay out of the rule; Removed too. The nine guarded states are those only the orchestrator sets. Small leftover risk: a state word before `AB#` (spike 0.13, desk point 8), such as "Prod Ready AB#12", could still move a story into an unguarded state by the Azure Boards app. Northwind does not use Prod Ready for now: its stories stop at UAT Ready, as it has no UAT or production deploy.
6. **Whether the rule stops the Azure Boards app is still unknown.** The app writes as its own service identity ("Azure Boards"), which is not in the group, so the rule should refuse it; 2552's acceptance criteria test that with a `Fixes AB#` merge after the Mon 14 Dec portal steps. Spike 0.13 saw `Fixes AB#` move a story to Done when the process had no Resolved state; "Factory Builds" now has four, so it may aim at one of them instead [inference, untested]. Integrated, UAT Ready, In UAT and Done are guarded; Prod Ready is human-set and not (finding 5).
7. **The portal shows a nine-action membership rule** without complaint, though Learn says the portal allows one action. Editing it in the portal was not tried; change it by REST.

## Open items

- The `Fixes AB#` test with the Azure Boards app (2552's acceptance criteria), after the owner's portal steps on Mon 14 Dec.
- The second engineer can no longer move factory stories into the nine states by hand; the owner tells them (note 4 of the six notes in progress).
- The rule is on the process "Factory Builds", so it applies in every project on that process, but its group lives in the factory project. Today only the factory project uses the process. If an engagement project moves to it, only this group's members could move that project's stories into the nine states, and ADO allows one such rule per group per type (finding 1). So decide, before the first engagement project uses "Factory Builds", whether this group serves every project (then move or copy it to the organisation level) or each project gets its own process.
