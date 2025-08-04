import argparse
from openai import OpenAI
from datetime import datetime
import os
import re
from dotenv import load_dotenv
load_dotenv()

'''
    testing packages
'''
import os
from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import UserMessage
from azure.core.credentials import AzureKeyCredential

API_KEY = os.getenv('OPENAI_KEY') if os.getenv('OPENAI_KEY') else '<YOUR_API_KEY>'
MODEL='gpt-4.1'

'''
    testing variables
'''
TESTING_ENDPOINT = 'https://models.github.ai/inference'
TESTING_MODEL = 'openai/gpt-4.1'
TESTING_TOKEN = os.getenv('GITHUB_TOKEN') if os.getenv('GITHUB_TOKEN') else '<YOUR_GITHUB_TOKEN>'

'''
    parse args
'''
parser = argparse.ArgumentParser()
parser.add_argument('--prompt', type=str, default='./prompt.txt', nargs='?', help='location of the prompt file')
parser.add_argument('--output', type=str, default='.', nargs='?', help='directory to store the output files')
parser.add_argument('--local', default=False, action='store_true', help='local testing, will use Github models')
args = parser.parse_args()
prompt_file = args.prompt
output_dir = args.output
is_local = args.local

'''
    read prompt from file, or use default prompt
'''
prompt = 'What is Keen\'s'
if os.path.exists(prompt_file):
    with open(prompt_file, 'r') as f:
        prompt = f.read()
print(prompt)

'''
    make a request to OpenAI
'''
if is_local:
    client = ChatCompletionsClient(
        endpoint = TESTING_ENDPOINT,
        credential = AzureKeyCredential(TESTING_TOKEN)
    )
    response = client.complete(
        messages=[
            UserMessage(prompt),
        ],
        model = TESTING_MODEL
    )
    output = response.choices[0].message.content
else:
    client = OpenAI(api_key=API_KEY)
    response = client.responses.create(
        model = MODEL,
        tools = [{
            'type': 'web_search_preview',
        }],
        input = prompt,
    )
    output = response.output_text

'''
    <TODO>: do something with the output

    Right now, save output to output_dir/result<TIMESTAMP>.txt
'''

print(output)

'''
    Function to sanitize filename across os
'''
def sanitize_filename(filename):
    return re.sub(r'[<>:"/\\|?*\x00-\x1F]', '_', filename)

'''
    Sanitize output file name: result<TIMESTAMP>.txt
'''
output_filename = 'result' + str(datetime.now()) + '.txt'
sanitized_output_filename = sanitize_filename(output_filename)
output_file = output_dir + '/' + sanitized_output_filename

'''
    Save output to output_dir/result<TIMESTAMP>.txt
'''
with open(output_file, 'w') as f:
    f.write(output)