# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute the approved #264 phase 1 claims. Trace real calls and explain any concrete counterexample with file and line. Focus on skills/coders/scripts/usage_controller.py and skills/milestone/process-roadmap/scripts/worker.py, the parity runner and their tests. Check D1 through D7 and both public adapters. Read-only source inspection only. No tests, gates, network commands, client probes or helpers on this machine. Give concise numbered findings and a single verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. O1 and O2. A fresh supervised walk qualifies once. Compatible installations, branches and sessions reuse evidence without borrowing a local grant or double spending. Locks, settlement and clear preserve this boundary.
- C2. O3. Only the observed account and workspace, exact model, version and compatible policy and inventory allow reuse. Retain #197 retry limits and #256 native proof.
- C3. O4 and O5. Previews, materialization, debits, edits, reporting and public advice respect the current permission and local ledger. Both provider copies and their tests enforce the contract.

## The change under review

The work from `6b2e6d10d1a1eb844d97d38b2d6c21c9fad86c12` to the working tree at `7fe63b5ff86e`. Its diff is `.planning/milestones/codex-qualification-reuse/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/codex-qualification-reuse/notes/reviews/phase-1-r1/diff.patch` | `a2894cebad7fd60e6af0d99ab686f6c3b5fecdccc2a9738a2748d40409ebcd76` |
| `.devtools/components/COMPONENTS.md` | `16d99169544103729f155b05a36ebfbde95cae49defc99d5b155896598a8e991` |
| `.devtools/components/decisions/0b9d006a135a45b9b892596a473c2729.json` | `b5661c0df9b6339150dabffd5839fcd813a26dc5b3b6bc6095ab0cdfddacac01` |
| `.devtools/components/decisions/d22089919b6e4950bfe87754ecc112c7.json` | `5491a5ae4c190e5f6f2a70a4920194743cf93fed43c31db2568a6fd62bc47386` |
| `.devtools/components/decisions/e87519f51ed54d569fc89651a3ea3ec6.json` | `74c883ae791005e5b0c5d93d6231b9fd026771a90c8e2ae1d5e41f476239a01f` |
| `.devtools/components/modules/_root.md` | `9f10618be3bbcd7521b8ff2c302d85a9925c6c59b66b675b76d89c9efff24b50` |
| `.devtools/components/modules/skills.md` | `bd6f34ad1ab106c2201a24f821ce6c52beddc7e06875c7e725b2bc472db61684` |
| `.devtools/components/receipts/822dc19f71db46d8934031b6d076468a.json` | `2e36c05d820c5da378b1d64a36d8efd89d871c4d49f279a9153de9ce9322f63f` |
| `.devtools/components/receipts/9c220147566b49d6b1e4c99f088438f4.json` | `107690284a6aef578852015848cd26e963541ea89c4b2b90884944ab03a8cc17` |
| `.devtools/components/receipts/acf5570c39be40ceac1e136621fb8d05.json` | `0b40c183e0a83f34ad09a0f72786719c3509ebff70a7ab31160d1fe3822dada7` |
| `.devtools/components/receipts/c716be22703145099bc6d3366dbdcbeb.json` | `1d762c3021bc8e9d13f46230d060af4d5bc97da7d9f2e05da4a8ced5548faf09` |
| `.devtools/components/receipts/e8e0fa515d2745c3826b83dde95e55dc.json` | `d5337773546c6848535191ca67611b1af4c6e5fdc90e410d56c4d68b7c7fc3e0` |
| `.devtools/components/receipts/ea4075f2ea77444db92f433a7a9e645f.json` | `5f82c7fe630c2ac917c6454f8dee3faa12bc2fd2a6793e2e68abc70aa74859c1` |
| `.devtools/components/scope-rulings/ci-local.json` | `64b98074527c87102e2b19f02a29f7ddc637c7fd1ca9a4489ef9104277aa10d7` |
| `.devtools/components/scope.json` | `38e95a17532358461237ca777d6e865f7373fd6364ad23e71b3dddc6a45d6168` |
| `.devtools/components/verification.json` | `be6d3ba097932601426934202346d49225f702ebe567ec58498ca1e2cee3643e` |
| `.devtools/reach-evidence.json` | `5824d6b343159e46fbd13eac122059d813081e47e6f8d2093d0d4990cd3d142f` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_publication-B3.json` | `b9fdfae1857362591c611834ece9014007c90e325ef4eafb92911a9532c37752` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_publication-B4.json` | `5e49b5b4b40e0adf6e4ead2691ba207efe155e13886fa7d04ca9fbc7ba6fb3a3` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_publication-bypass-dvtm.json` | `09b2f081b2e57c9b92a8f40f748c504407079022d89ba11e41a473b70a507ddb` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_publication-bypass-dvtp.json` | `09b2f081b2e57c9b92a8f40f748c504407079022d89ba11e41a473b70a507ddb` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_publication-cases.json` | `9e8f03ef0bf531d3804cb0757009e95d87f1dff27fb2c5bbc1e9faa822fb0cc4` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_publication-changed_input-dvtm.json` | `dfb9df46a8f7743bf6ec4bc591a4625cde279fe32171ee5aeb42e4c511599ce5` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_publication-changed_input-dvtp.json` | `dfb9df46a8f7743bf6ec4bc591a4625cde279fe32171ee5aeb42e4c511599ce5` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_publication-changed_model-dvtm.json` | `6eca7c1f99fd9a905c677b1d82d2d0e8367421b448b3e6b8239b7958ab3684ee` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_publication-changed_model-dvtp.json` | `6eca7c1f99fd9a905c677b1d82d2d0e8367421b448b3e6b8239b7958ab3684ee` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_publication-original-dvtm.json` | `398655478beb02f6a5878661092aa9b48ef67819e71a0b5d374e18a68ad136a6` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_publication-original-dvtp.json` | `398655478beb02f6a5878661092aa9b48ef67819e71a0b5d374e18a68ad136a6` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_publication-restored-dvtm.json` | `77571a867f7541de1501be4de434032500c26cccfe28c4dc4ddab8f74e436876` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_publication-restored-dvtp.json` | `77571a867f7541de1501be4de434032500c26cccfe28c4dc4ddab8f74e436876` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_reuse-A1.json` | `047ac84be0f0b4d6036112fbdd845911c7cd037a66f2147a98e757bb7a4cb944` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_reuse-C2.json` | `7977a7c2b69f364d219347b404426400cb07cb8d21f6c7664c78b991c6e8bc09` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_reuse-bypass-dvtm.json` | `986f36b90c4d8440fb4d3f979a7fb7f8efb1ae813729280002ab8397d2ce18ef` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_reuse-bypass-dvtp.json` | `986f36b90c4d8440fb4d3f979a7fb7f8efb1ae813729280002ab8397d2ce18ef` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_reuse-cases.json` | `d5df26234616678a05b60f1d8459aa5e8cd828616c50de7302df1192b74e084b` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_reuse-changed_input-dvtm.json` | `b16a83730c04cee55545fe37ab145e18ef91a9abff86f9138a6f24b86e6d46f9` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_reuse-changed_input-dvtp.json` | `b16a83730c04cee55545fe37ab145e18ef91a9abff86f9138a6f24b86e6d46f9` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_reuse-changed_model-dvtm.json` | `c18e3e0ffdcc377dc9b25bdc810ddd6a396362e97103c619af41fe5cc0fcbadf` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_reuse-changed_model-dvtp.json` | `c18e3e0ffdcc377dc9b25bdc810ddd6a396362e97103c619af41fe5cc0fcbadf` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_reuse-original-dvtm.json` | `ee219c3bb389076a20bb59acd2bb301ee6903d559da5899681f49422d744a793` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_reuse-original-dvtp.json` | `ee219c3bb389076a20bb59acd2bb301ee6903d559da5899681f49422d744a793` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_reuse-restored-dvtm.json` | `7dca94022e6a7cd2baaed99c18325134c50f8c5b9e629397ee152956cb427260` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_reuse-restored-dvtp.json` | `7dca94022e6a7cd2baaed99c18325134c50f8c5b9e629397ee152956cb427260` |
| `.planning/milestones/codex-qualification-reuse/evidence/phase-1/repair.json` | `ce1dece30c832fd40a4f12839c78d378036428faf4ae29e33c06e05eb7f19bbf` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-capture.md` | `1d488769d46e71b21d61e580d4d7de0173986faeb2c76d71f160ab5dc3a6d492` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-corpus/README.md` | `5a497fc100189facb8ea4ec3464f4ad2350d3f67985a439f2ebe375298d12fbc` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-corpus/account-schema.txt` | `d933dec61a0316efad1a17f9216da10ac5576c21ec193b6f7dc3ebb3d5efa036` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-corpus/baseline.txt` | `eed0fca36f61f6cec47538d3c0198c190af52a4ee6dc9a2a3437ae4e16e5006d` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-corpus/expected.json` | `1587cb738cf1b51a51983a7a12cb658b9a87669126ce9bcb19477b6cd4a74ec8` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-corpus/first-result.txt` | `cf26e1811f4e80f05888daffc75766e726bf52e076b2e3a88dc1f53543d8f2b3` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-gate.md` | `5523391925bc82a83502cfb22358dac4a8f05cc1251cdea0dc8edd08093ee97f` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-model/README.md` | `00c4427b3ef208f85eb63914d443740eafb561c341cffbab3bf72b0ee74d4149` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-model/codex_qualification_publication.orm.yaml` | `4fef89b00c5ccc73b8ab2a0f827a20e879e0e3bb7067e44dbf2f23e92645903a` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-model/codex_qualification_reuse.orm.yaml` | `aec0b457b1629153720a91feaab95dda89b6aebf7447589109e9315822b429c1` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-model/conformance.json` | `5efb86a0fcd49b3090bb3373d6d52e4864e31552332a61c2f38b1e48aec83839` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-model/delta.json` | `2f0ffb0ca673b4aea90cf9e2819de721ccca921b41e4eebe981f9c76c3ee33ec` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-model/model.orm.yaml` | `74e932903b14886844665d457c91b5497176690dea83c8bfe0cc42e819e94131` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-model/model.recovery.json` | `4d21c261d9ab6ac671bdcaa745655505a713461c473772f60f73589726fb8f06` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-model/model.verbalization.txt` | `064e7d9e0cadd4b433743f4e394447054c8f6d51b905f2f2d82592ef26756d43` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-model/qualification/bindings.txt` | `ad59cbf3d4cf8e31523b4e57200f1c4eefd0ef243e8bd29d085e47f1ca0b0fbc` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-model/qualification/conformance.json` | `2747939be820ff100efabe26aa711dffce55d82402984d3f0b65d65608041c49` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-model/qualification/model.orm.yaml` | `b0cb39c46c182ac5878b7ade4b7a4973715ad608c775bd6665865d4f878875be` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-model/qualification/model.verbalization.txt` | `96b6fdd597a49e5a8b5eac14bf1a2b205dffd523686af6e82a7c657e3ab1cef5` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-model/recovery-results.json` | `d2eef07a15ce56b1a61a5bd88c2cbee18d5e0e0313c97382f6441e2d58c5738b` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-readiness.json` | `3c10a8ca4ba60bd8ef3bdef6a08bf7c1dfd8b2cfe441e83291b3fcd23def6679` |
| `.planning/milestones/codex-qualification-reuse/notes/phase-1-spec.md` | `e54de44a7e866bf21e9be53f9412e8cef6588cf70fcc5c7dc454c4e3f8d6a4a5` |
| `.planning/milestones/codex-qualification-reuse/notes/reach-start.json` | `3f603a5b175f77726c07ed4468cf925b086df23fbc5314716408cb70e23c62c6` |
| `devtools/PLUGIN_VERSION` | `157aa2eb5a1c1c510c6cb05272c42b59ffb78970690873a3abe8fce7d8135c08` |
| `devtools/ci_local.sh` | `06e7c4eebabc3563d6eef09e14ed149270263b3daa4f9f8b85942b111a9e28d5` |
| `devtools/plugin_parity.py` | `8f526d00713409741fc6b0b78659150e19f1904f8799837fff35f23d497ea1f3` |
| `devtools/release_plugins.py` | `37e1b0f36a3fc9d1cad5b1792c2c34eb10a2d2f2fdc921be3bebeef5fee8eff6` |
| `docs/coders.html` | `d45354b301d4beac24e550557913e6fe1a25378e9e89f5d8f28b7387d8fa91d4` |
| `docs/milestone.html` | `65c1d1f144a2c5e09e66bb5607f1ddf74ffc52d0d53f12ecbcaa1883a7c77085` |
| `docs/phase.html` | `2f175009f66aa11f782891e80a78559ba91d74679fb93cd01cc80fd8c0c958ca` |
| `docs/token-accounting.html` | `37d09b297b1d6c4b24418cf8645cf64b2e407493c8e39a82a4b9b671fea2b501` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `3f1f42b201e387547827ee451a8bb26e9ca852449e34ef6202800867c6553a0d` |
| `plugins/dvtm/skills/coders/SKILL.md` | `72303a98a68a5970c05970edbee038c3cc425546e6b6d9eba738d12aeb179b78` |
| `plugins/dvtm/skills/coders/scripts/usage_controller.py` | `94d42699603fcd0dc8e7e8dc198b061ecd74dc6d1b4e00dffb0a1c4c8cb7b56d` |
| `plugins/dvtm/skills/process-milestone/SKILL.md` | `492315a706c76f68272d540ff5451b787013d86e9fa330ec89e19c62c0e3c78b` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `ddbbe153692134d3c5ca851a4ef5b9a74e2069a02fd01071a280e7baadeb37bf` |
| `plugins/dvtm/skills/process-roadmap/references/dispatch.md` | `254b3e74710f90b3f4042123a2df3ea6861d28c265cc98b440ed1f472a01f6ef` |
| `plugins/dvtm/skills/process-roadmap/scripts/worker.py` | `436d1c1ec8f7275d4daf8aedbdd4d9a8578fd39e1c57f00a9aa0366e480a8744` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `6d57c16d0ea3d5e7f17e23ec1001dcc43318a54a7e20bbaf34474109f604bf82` |
| `plugins/dvtp/skills/coders/SKILL.md` | `267bba94c027884a19b64a10690f6fb2f73a29874ea75bb94e326a0807becb73` |
| `plugins/dvtp/skills/coders/scripts/usage_controller.py` | `94d42699603fcd0dc8e7e8dc198b061ecd74dc6d1b4e00dffb0a1c4c8cb7b56d` |
| `plugins/dvtp/skills/process-milestone/SKILL.md` | `500ab7a0b3df3231401a974e74bde3347922fb1724241993c7fa90c68af95860` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `f8230c90c51c14223b3dd764518557a1f2f722f5545c9baffed5c1a762b0b8f1` |
| `plugins/dvtp/skills/process-roadmap/references/dispatch.md` | `254b3e74710f90b3f4042123a2df3ea6861d28c265cc98b440ed1f472a01f6ef` |
| `plugins/dvtp/skills/process-roadmap/scripts/worker.py` | `436d1c1ec8f7275d4daf8aedbdd4d9a8578fd39e1c57f00a9aa0366e480a8744` |
| `skills/coders/SKILL.md` | `481e9b30a5500e54e491b624447332727fb885a47032cb2957154e6419115d09` |
| `skills/coders/scripts/usage_controller.py` | `94d42699603fcd0dc8e7e8dc198b061ecd74dc6d1b4e00dffb0a1c4c8cb7b56d` |
| `skills/milestone/process-milestone/SKILL.md` | `2d83706f6db462cbf149cfcb94ab04714e57c7904c275f8b99d69626e29ce62a` |
| `skills/milestone/process-roadmap/references/dispatch.md` | `254b3e74710f90b3f4042123a2df3ea6861d28c265cc98b440ed1f472a01f6ef` |
| `skills/milestone/process-roadmap/scripts/worker.py` | `436d1c1ec8f7275d4daf8aedbdd4d9a8578fd39e1c57f00a9aa0366e480a8744` |
| `skills/phase/process-phase/SKILL.md` | `b5559b9387d55ddcb58914bb2a87b48c7f082e96e5b9e6be65fe82f9acfa3072` |
| `tests/fixtures/plugin-parity/cells.json` | `1d8d89a223d99e6ad629a0f7bb02ced4c62eacb184f0677dd834e3779dc2d259` |
| `tests/fixtures/plugin-parity/documents.json` | `609fa9478472ccfb1a457e258034c1619c2d232e24ca28d8d0f185bb18c9a6a5` |
| `tests/test_plugin_parity.py` | `f80968e02a3fe1ff7b268721a2f382cc6cfbab70bf188ff24f8aa74e25760996` |
| `tests/test_process_roadmap.py` | `cc9abf811571d64a83cbffd5bc3a32c9d4b432645d3a1eac001c203e79e3033e` |
| `tests/test_process_roadmap_dispatch.py` | `2307548a15a7ab44e76935e36f240e079a3fd413efe9d4ed13c68428e70e1051` |
| `tests/test_usage_controller.py` | `2efbc5ee5f65241dd993a798a68229b2fa0acc003c16f7978d15ead9647506bf` |
| `tests/test_usage_journey.py` | `2ecab5e1577da9c14a8973124a03789257fb9386e74f4fa1e008bb17999b63a4` |
| `tests/test_usage_progress.py` | `61b8bf0b6fde4a5000f2e63b2870957205a35cb0cbeec1ba8d9d2a07282a29c7` |

You may read anything else in the repository that helps you answer.

## A standing check: code fitted to its examples

Whatever the question above, also look in the code this change adds or changes for a
solution that handles the examples in its tests and fixtures, and not the whole class of
input it is given:

- a regular expression, string split, slice or index over structured text (JSON, YAML,
  TOML, source code, paths, command lines) that a parser or an existing reader in this
  repository already reads;
- a pattern over output this project renders itself (a report, a table, a log line), where
  the code could have been handed the data instead;
- a pattern fitted to the fixtures: it matches every committed example and fails on a
  legal input with other whitespace, quoting, casing, nesting, Unicode or a line break;
- a branch on one literal name, file or message, added to make one case pass;
- a second matcher for something an existing helper already does.

A regular expression is not a finding in itself: one that states the whole grammar of a
flat token (an identifier, a version number, a hex digest) is the right tool. For each
suspect, build a legal input that the tests and fixtures lack and run the code on it.
Report a finding only with that input: what the code returned and what it should have
returned. A suspicion with no breaking input is style: label it so. In your list of what
you checked, name each matcher you tried and the input you tried it with.

Form your initial opinion independently. Compare the diff with its approved baseline.
For each material new or changed decision, check the following evidence.

- GND-first. Name the decision owner and guarded rule for each changed public outcome.
  Trace facts to sources. Unless Legacy applies, compare the diff with the declarations
  even when checks are clean. Challenge a procedural claim. Flag an undeclared policy or
  ignored verdict with an input and consumer. For an external predicate, inspect the unsupported
  capability, input and result contracts, unavailable case, scoped ruling and regression.
- MVP-first. Identify the first real input, public action, expected output and checkpoint.
  Challenge each prerequisite with an omission result or a scoped constraint.
- Structured inputs. Follow the existing reader from source bytes to typed values
  and check each consumer for a second parse of rendered output.
- General repairs. State the failed invariant. Reproduce the original case, then vary
  a legal input with the model fixed. For a modeled decision, try a changed model
  with the original input fixed. Show which public result changes in each challenge.
- Reuse first. Name the existing component, the search or implementation evidence,
  and what the change reuses, adapts or adds.
- Executable evidence. Record independent expected and observed public outcomes for
  the allowed case, refusal and bypass control. Report missing proof, a second decision
  owner or a reproduced failure against the affected change in the existing ledger.

## Rules

- Read only. Do not edit, create, stage, commit, push or post anything.
- Do not open `.env` files, keys, tokens, `auth.json` or any other credential file, and do
  not print environment variables. If you need one, name it and go on without it.
- A finding names its file and line and the consequence someone would observe. Run what
  you can to show it; where you only read, say so.

## What to return

1. Findings, each with an id (F1, F2, ...), file and line, what is wrong, the observable
   consequence, and how to reproduce it. A finding with no observable consequence is
   style: label it so.
2. What you checked and found true.
3. What you could not check, and why.
4. A last line: `VERDICT: APPROVE` or `VERDICT: CHANGES_REQUESTED`.
