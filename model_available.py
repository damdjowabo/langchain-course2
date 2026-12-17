from dotenv import load_dotenv
load_dotenv()
from openai import OpenAI
client=OpenAI()
print('\n'.join(sorted(m.id for m in client.models.list().data)))