
### Qwen's 3.8 Max, Thinking: Model Evaluation.

The response from Qwen's 3.8 Max model, set to Thinking, returned a properly formatted JSON result with all 21 modules correctly labeled and listed in the same order specified in the prompt. It also returned 0 unverified connections for every module. Because the prompt explicitly instructed the model to record any connection jack whose state could not be visually determined as an UnverifiedConnection, the returned VerifiedConnections counts are treated in this evaluation as confident assertions rather than estimates.

Qwen 3.8 Max returned the correct connection count for 8 of the 21 modules, giving it an exact-count accuracy of roughly 38%. The overwhelming majority of its incorrect results were overcounts: 12 of the 13 incorrect module counts were overcounted, while only 1 was undercounted. Unlike Gemini 3.6 Flash, however, the magnitude of Qwen's errors was comparatively small. The average miscount across the incorrect results was approximately 2.6 jacks, indicating that the model generally did not overcount by large margins. The largest discrepancies occurred with Dexter, which was overcounted by 6 connections, and HexMix VCA, which was overcounted by 8.

This result is notable in the context of Qwen's published descriptions of its visual capabilities. Available documentation for Qwen's Max model states that, "Compared to the enhanced version, further improvements have been made to visual reasoning and instruction-following capabilities, offering a higher level of visual perception and cognitive understanding. It delivers optimal performance on an even broader range of complex tasks." The documentation further states that the model can "...significantly surpass all previous best results from open-source LVLM models, but also perform on par with Gemini Ultra and GPT-4V in multiple text-image multimodal tasks."

Additional third-party sources also characterize the Qwen family as a highly capable multimodal model family. insiderLLM.com states, "While everyone was talking about Llama and DeepSeek, Alibaba quietly built the best open-source model family in the world," while benchmarklist.com places Qwen 3.8 Max in the #2 position for multimodal vision-language responses out of 24 tested models, directly below Claude Fable 5.

This benchmark does not contradict those capability claims or existing benchmark results. Instead, it provides another example of how strong performance on broad multimodal and visual-language evaluations does not necessarily establish equivalent performance on every form of visual verification. Although Qwen's errors in this condition were generally smaller than Gemini's, it still correctly identified only 8 of 21 module connection counts and reported no uncertainty for any visually ambiguous states. The results therefore suggest that highly technical, fine-grained visual verification and uncertainty handling may benefit from more specialized benchmarking, not only for the Qwen family, but for publicly available AI models more broadly.



#### Sources:

1. https://benchmarklist.com/benchmarks/chatbot_arena_vision/
2. https://insiderllm.com/guides/qwen-models-guide/
3. https://github.com/QwenLM/Qwen-VL