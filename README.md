## Scripts to query LLMs for honeypot websites

Contains script that queries OpenAI's `gpt-4.1` through the Responses API. 
Reads prompt file, saves response from model to `output_dir/result<TIMESTAMP>.txt`

* How to run
```
python query.py --prompt path/to/prompt/file --output path/to/output/dir --local <if local testing>
```
