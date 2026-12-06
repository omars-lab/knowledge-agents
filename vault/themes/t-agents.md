---
id: t-agents
title: Agents in practice
visibility: public
---

# Agents in practice

What an agent is, how far it can be trusted on its own, and where people stay in charge.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## Reading order

1. [[q-what-makes-an-agent]] What makes a system an agent rather than a chatbot?
2. [[q-agent-reliability]] How reliable are agents on long, many-step tasks today?
3. [[q-workflow-or-agent]] When should a task use a fixed, scripted workflow instead of an agent that decides its own steps?
4. [[q-human-in-the-loop]] Where should a person stay in the loop when an agent acts?
5. [[q-many-agents-together]] Can many AI agents working together do what one model alone cannot?
6. [[q-agent-hidden-instructions]] Can an AI agent be stopped from following instructions hidden in the pages, emails or files it reads?
7. [[q-agent-access-limits]] How much access to a company's systems and data should an AI agent be given?
8. [[q-agent-file-search-or-index]] Should an agent find what it needs by searching files directly, or through a prebuilt search index?

## How they depend on each other

```mermaid
graph TD
  q_what_makes_an_agent["q-what-makes-an-agent"]
  q_agent_reliability["q-agent-reliability"]
  q_workflow_or_agent["q-workflow-or-agent"]
  q_human_in_the_loop["q-human-in-the-loop"]
  q_many_agents_together["q-many-agents-together"]
  q_agent_hidden_instructions["q-agent-hidden-instructions"]
  q_agent_access_limits["q-agent-access-limits"]
  q_agent_file_search_or_index["q-agent-file-search-or-index"]
  q_what_makes_an_agent --> q_agent_reliability
  q_what_makes_an_agent --> q_workflow_or_agent
  q_agent_reliability --> q_workflow_or_agent
  q_agent_reliability --> q_human_in_the_loop
  q_what_makes_an_agent --> q_many_agents_together
  q_agent_reliability --> q_agent_access_limits
  q_agent_hidden_instructions --> q_agent_access_limits
```
<!-- catalog:generated:end -->
