# Routing component review

The phase 3 change scan compared against 1d41164f. These are the decisions on its similarities.

- hook_setup.plan owns the local hook transaction. phase_tool.wave_searched_receipts reads a roadmap wave’s search evidence. Neither can substitute for the other.
- prompt.provider_active must run in a standalone copied companion without importing a provider. Keep this bounded settings read local to the companion. The setup reader owns delivery diagnosis. Compare their outcomes with dual-provider, binding and opt-out tests.
- setup.provider_settings reads project plugin settings. components_index.run_loads inspects Python execution relationships and cannot decide which plugins the project enabled.
- check.project_route already loads setup.project_route from its trusted delivery. Keep this delegation. A Git snapshot under review cannot supply that resolver.
- setup.project_workflow is the history and sync part of setup.project_route. Reuse the extracted logic during configuration.
- setup.verified_provider checks the manifest. setup.check_plugin_skill checks the delivered entry and its namespace. The renamed-manifest control requires both checks.

The final strict scan also recognizes devtools/plugin_parity.py as a caller of routing.setup. The graph reads the runpy invocation directly. The initial explicit annotation duplicated that inference and was removed before staging. The repeat namespace and launcher search added five files to the original 119. The additions were the preview fixture, workflow-routing instructions, hook_setup.py, prompt.py and the guard tests. Each is part of this phase.

The repair introduced four further similarities. Reuse plugin_owner for the fallback shared by setup, opt-out and project_route. The per-installation plugin_route handles delivery and companion compatibility while project_route reads history. Keep the two boundaries separate. Adapt plugins.build.header_scalar to the independent installation check, since an installed plugin has no copy of the repository builder. Verify the shared subset with test_paired_header_builder_subset. The routing_fields parser checks skill frontmatter. components_index.entry_commits reads component history and provides no compatible parser.
