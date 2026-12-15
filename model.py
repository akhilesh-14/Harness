import os
from openai import OpenAI

# The one place the model is configured.
#   - cheaper for a workshop → a "-mini" / "-nano" variant (e.g. "gpt-5-mini")
#   - this default            → "gpt-5.5"
#
# The client reads OPENAI_API_KEY from the environment at request time
# (the server loads it from .dev.vars on startup).
model = "gpt-5.5"

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))