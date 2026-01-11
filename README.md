n8n-local
========

Configuration files and workflows for locally hosted n8n instance that supports python execution and ollama-based LLMs. 

Table of Contents
-----------------

- [File organization](#file-organization)
- [Setup](#setup)
- [Workflows](#workflows)
- [License](#license)

File organization
-----------------

```bash
.
├── README.md
├── compose.yaml
├── data
│   ├── http_request_headers.json
│   └── test.json
├── Dockerfile
├── LICENSE
├── n8n-task-runners.json
├── src
│   └── functions.py
└── workflows
    └── TrendTracker.json
```

Setup
-----

To enable python code execution in n8n use docker compose based installation. 

In the n8n-task-runners.json from the n8n repo, add the python packages to be used in workflows (`N8N_RUNNERS_EXTERNAL_ALLOW`). Add the corresponding installation command in Dockerfile.

In compose.yaml add
"`volumes: \ - ./n8n-task-runners.json:/etc/n8n-task-runners.json`".

Run the following in the current folder (with Dockerfile, n8n-task-runners.json, compose.yaml)
```bash
docker build -f Dockerfile -t n8nio/runners:custom .
docker-compose up -d
```

For writing/reading from the host file system, adjust docker compose (compose.yaml) file to include volume for host-container data sharing by adding 
"`- ./workflow_scratch:/tmp/workflow_scratch`" in volumes and 
"`- N8N_RESTRICT_FILE_ACCESS_TO=/tmp/workflow_scratch`" in environment sections.

See the following links in case of issues:
- https://docs.n8n.io/hosting/installation/docker/
- https://github.com/n8n-io/n8n/issues/23313
- https://docs.n8n.io/hosting/configuration/task-runners/#adding-extra-dependencies 
- https://community.n8n.io/t/struggling-with-external-runners-image/215864/2 
- https://community.n8n.io/t/cannot-read-file-after-rendering-ffmpeg/77443/4
- https://github.com/n8n-io/n8n/issues/23781 

For ollama bindings out of the container listen on all interfaces, e.g., using the following environment variables
"`export OLLAMA_HOST=0.0.0.0:11434`"
"`export OLLAMA_ORIGINS="*"`"
and use `host.docker.internal` (instead of localhost) as the Base URL in the n8n node. 

See the following for more info on using ollama with n8n
- https://docs.n8n.io/integrations/builtin/cluster-nodes/sub-nodes/n8n-nodes-langchain.lmollama/common-issues/#if-only-ollama-is-in-docker 
- https://objectgraph.com/blog/ollama-cors/ 
- Alternatively it could be served within the same docker network https://community.n8n.io/t/unable-to-connect-n8n-to-local-ollama-instance-econnrefused-error/90508/9 


Workflows
---------

- **TrendTracker**: Workflow that retrieves info on the trending blog posts, tools, developments etc. from [Hacker News](https://news.ycombinator.com/newest). It gets the content of the top 30 urls from the source and feeds the cleaned html body to ollama for summarization and categorization, finally storing the info on the disk. 

![Workflow image](data/TrendTracker.png)

License
-------

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.