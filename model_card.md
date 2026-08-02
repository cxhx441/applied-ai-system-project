# Reflection and Ethics

## Limitations and Biases
*What are the limitations or biases in your system? What would you improve given more time?*
- The catalog is small, with only 20 songs and genres represented by 1-2 entries. The same songs would always get recommended without nuance when considering a favorite genre parameter.
- Genre/mood scoring must be exact for points (get a +3/+2 when matched). Zero points are awarded for similar but slightly different genres/moods.
- Retrieval is plain genre/mood lookup. Does not handle semantic searches with freeform taste descriptions.

## Potential Misuse and Mitigations
*Could your AI be misused, and how would you prevent that?*
- The biased genre/mood generalizations in the knowledge base could sound more authoritative once phrased fluently by the LLM than they deserve to.
- To mitigate, have a real music expert come up with descriptions and crossover/more nuanced genres/subgenres. 

## Surprises During Reliability Testing
*What surprised you while testing your AI's reliability?*
- Stumbled upon the free-tier 5 req/min limit (by hitting it, not reading docs). The fallback guardrail handled the 429 error failure correctly.
- Gemini's JSON response can sometimes come wrapped in ```json code fences that needs to be stripped before parsing.
- LLM rate limit actually drove more design decision than the responses did; Instead of a separate call for each song (original design), they are batched in one call.

## AI Collaboration
*Describe your collaboration with AI during this project. Identify one instance when the AI gave a helpful suggestion and one instance where its suggestion was flawed or incorrect.*
- Helpful: Claude was helpful in designing the RAG implementation on top of the existing Mood Machine project. It was able to generate fake genre/mood descriptions for the corpus as well.
- Flawed: Claude's first instinct was to send the song data individually to the LLM for evaluation, rather than sending all songs together in a single prompt. Additionally, Claude tried to run main.py after every change, which would burn through the free-tier API usage. Had to explicitly direct it to use a fake API call for standard testing.
