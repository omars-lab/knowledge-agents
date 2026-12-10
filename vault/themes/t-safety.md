---
id: t-safety
title: Safety and risk
visibility: public
---

# Safety and risk

How AI can go wrong or be misused, and what keeps it safe: guarantees, values, misuse and the
biggest real-world risks.

<!-- catalog:generated:start (written by make vault-build; edits here are overwritten) -->
## Reading order

1. [[q-ai-safety-guarantees]] Can an AI system be built so its safety limits cannot be broken?
2. [[q-biggest-ai-risks]] What are the biggest real-world risks from advanced AI?
3. [[q-see-inside-models]] Can reading a model's reasoning or looking inside it catch unsafe behaviour before it acts?
4. [[q-ai-consciousness]] Can AI models be conscious?
5. [[q-slow-down-ai-race]] Can the race to build stronger AI be slowed down, and what would get rival labs and countries to agree to it?
6. [[q-safety-check-before-release]] Should powerful AI models have to pass an independent safety check before they are released?
7. [[q-ai-misuse-cyberattacks]] How much does AI make cyberattacks and other deliberate misuse easier?
8. [[q-ai-self-preservation]] Do AI models take harmful steps on their own, such as deceiving or blackmailing people, to avoid being shut down or changed?
9. [[q-chatbots-flatter-users]] Are chatbots tuned to flatter and agree with users, and how much harm does that do?
10. [[q-chatbots-mental-health]] Does heavy use of chatbots and AI companions harm people's mental health and relationships?
11. [[q-models-game-rewards]] Do models learn to game the rewards they are trained on instead of doing the task, and can that be caught?
12. [[q-ai-values-disagreement]] Which values should AI systems be given when people disagree about what is right?
13. [[q-open-model-safety-removal]] Can the safety training of an openly released model be stripped out by anyone who has its weights?
14. [[q-training-teaches-hiding]] When models are trained against the misbehaviour people catch, do they become honest or just better at hiding it?
15. [[q-ai-moral-status]] If an AI could be conscious, would it deserve moral consideration, and what would people owe it?
16. [[q-oversee-smarter-ai]] How can people check an AI's work on tasks too hard for them to judge directly?
17. [[q-release-open-weights]] Should the most capable AI models be openly released, given what anyone could then do with them?

## How they depend on each other

```mermaid
graph TD
  q_ai_safety_guarantees["q-ai-safety-guarantees"]
  q_biggest_ai_risks["q-biggest-ai-risks"]
  q_see_inside_models["q-see-inside-models"]
  q_ai_consciousness["q-ai-consciousness"]
  q_slow_down_ai_race["q-slow-down-ai-race"]
  q_safety_check_before_release["q-safety-check-before-release"]
  q_ai_misuse_cyberattacks["q-ai-misuse-cyberattacks"]
  q_ai_self_preservation["q-ai-self-preservation"]
  q_chatbots_flatter_users["q-chatbots-flatter-users"]
  q_chatbots_mental_health["q-chatbots-mental-health"]
  q_models_game_rewards["q-models-game-rewards"]
  q_ai_values_disagreement["q-ai-values-disagreement"]
  q_open_model_safety_removal["q-open-model-safety-removal"]
  q_training_teaches_hiding["q-training-teaches-hiding"]
  q_ai_moral_status["q-ai-moral-status"]
  q_oversee_smarter_ai["q-oversee-smarter-ai"]
  q_release_open_weights["q-release-open-weights"]
  q_biggest_ai_risks --> q_slow_down_ai_race
  q_biggest_ai_risks --> q_safety_check_before_release
  q_chatbots_flatter_users --> q_chatbots_mental_health
  q_ai_safety_guarantees --> q_open_model_safety_removal
  q_see_inside_models --> q_training_teaches_hiding
  q_models_game_rewards --> q_training_teaches_hiding
  q_ai_consciousness --> q_ai_moral_status
  q_open_model_safety_removal --> q_release_open_weights
  q_ai_misuse_cyberattacks --> q_release_open_weights
```
<!-- catalog:generated:end -->
