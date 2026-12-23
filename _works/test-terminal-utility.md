---
title: "Terminal Log Utility"
subtitle: "Testing inline shell script framing and JetBrains Mono output"
category: "Scripts"
date: 2026-12-10
stack: "Bash / Zsh"
featured: true
summary: "Dummy utility testing monospace terminal embeds, horizontal scroll handling, and technical metadata cells."
repo_url: "https://github.com/RudraAsthana"
specs:
  - label: "Shell"
    value: "POSIX sh / Bash"
  - label: "Storage"
    value: "Plain Markdown tables"
---

This test page verifies how terminal scripts and command output appear using only `JetBrains Mono` and the neutral graphite surface.

{% capture term_out %}
DATE        CATEGORY      DURATION   STATUS
2026-12-08  Reading       90m        Done
2026-12-09  Typesetting   65m        Draft
2026-12-10  Scripting     40m        Done
{% endcapture %}

{% include embed.html type="terminal" cmd="./log_entry.sh --summary" lang="BASH" output=term_out fig="FIG. 01" caption="Sample tabular terminal output verifying fixed-width column alignment." tech="JetBrains Mono" %}
