"""All the wording and descriptions the generator needs, kept in one place. Edit the text here, run generate_assets.py, and the pictures are redrawn.
(The page is built from pictures, so editing README.md by hand no longer changes the visible text.)"""

AWARD = 'In 2025, at Trianz, one of my former employers and a **digital consulting company**, I built a **real-time agentic voice assistant** that automates **insurance claims adjustment** through natural conversation, powered by Amazon Nova Sonic and Nova Pro, speech and multimodal foundation models from Amazon Bedrock. It secured **global runner-up recognition** in the 2025 Amazon Nova Partner Demo Competition hosted by AWS, outperforming **leading global consulting firms** such as **Deloitte and Accenture**. I also presented and explained the solution as part of the competition demo.'
FORD = 'In 2026, at Ford Motor Company, I architected and delivered, end to end, a customer-facing **Conversational AI** solution that withstood **1,000+ red-team attacks with 0 breaches**, covering prompt injection, jailbreaks, data extraction, malicious URLs and unauthorized API access. It earned **recognition from Ford\'s Executive Chair, Bill Ford, and CEO, Jim Farley**, for **Generative AI quality**.'
ACADEMIC = 'In 2020, I graduated from SRM IST, India with a Bachelor of Technology (B.Tech) in **Information Technology**, scoring **92.66%** (**First Class with Distinction**). I completed the programme ranked **2nd out of 200 students**, earning the **Academic Excellence Award**, and I also received a **recommendation letter** from the **Head of the IT Department**.'
COMMENDATION = 'In 2023, during my Master of Science (MS) at the National University of Singapore (NUS), I did my capstone project at **ST Engineering**, Singapore. I solved a problem in-house by delivering a predictive analytics solution for the **Singapore Police Force** that the team had struggled with for a year and was preparing to hand to a consulting company, saving ~**$150K**, and I received a **Letter of Commendation** from the Manager of the **Digital Applied Intelligence Business Unit** at ST Engineering.'
PROJECTS_INTRO = 'Beyond my professional work, I build end-to-end, open-source systems in my own time. They push the same ideas I use at work further, and each one is a complete working project, listed here with everything it uses:'
AWS_LINK = dict(label='Official AWS Recognition:', text='2025 Amazon Nova Partner Demo Competition Winners', url='https://aws.amazon.com/blogs/apn/celebrating-innovation-announcing-the-2025-amazon-nova-partner-demo-competition-winners/')
DEMO_LINK = dict(label='My presentation:', text='Watch the solution demo (3:01)', url='https://www.youtube.com/watch?v=xyfuDkDKELg&t=181s', note='(Featured in the official AWS announcement above).')
HEADINGS = dict(award='Global award-winning work', ford='Executive Chair and CEO Recognition from Ford', commendation='Letter of Commendation from ST Engineering, Singapore', academic='Academic Excellence Award', projects='Built on top of my day job', expertise='From algorithms to production AI', tech='Tools & technologies I use', contact='Get in touch')
ALTS = {
 "top-awards": "Awards: Ford Executive Chair and CEO recognition, AWS Nova runner-up 2025, ST Engineering commendation and Academic Excellence Award",
 "top-projects": "Projects: 6 open-source systems",
 "top-expertise": "Expertise: from algorithms to production AI",
 "top-tech": "Tech Stack: tools and technologies I use",
 "top-contact": "Contact: let's build together",
 "top-hero": "Apurva Anand. M.S., Business Analytics, National University of Singapore. Impact: $350K+ additional annual revenue at Ford, India, from conversational AI; $1.6M+ revenue generated at Trianz, India; complex-prompt accuracy raised from 44% to 59% on Google's Gemini through RLHF, via Turing; $150K projected annual savings at ST Engineering, Singapore, from predictive analytics for the Singapore Police Force; $235K annual fraud losses prevented at 360dialog, Germany, from fraud detection, as a data science consultant; and 500+ active users at Clanity, India, a company Apurva founded, covering business strategy, recommender systems and full-stack development.",
 "h-award": "Global award-winning work",
 "aws-nova-competition-results": "Amazon Nova Partner Demo Competition results: TCS first place, Trianz and SyncWords finalists",
 "h-academic": "Academic Excellence Award",
 "h-projects": "Built on top of my day job",
 "tile-claims": "Agentic Claims Adjudication: multi-agent AI for motor claims on AWS. 98.7% decision accuracy on held-out claims, 0 successful red-team attacks, $0.035 model cost per claim, 525 tests. Uses Strands Agents, MCP, Amazon Bedrock, Guardrails, Knowledge Bases, Data Automation, AgentCore Memory, QLoRA fine-tuning, FastAPI, React, TypeScript, ECS Fargate, CloudFront, WAF, Cognito, DynamoDB, Glue, Athena, QuickSight, CDK and more.",
 "tile-mcp-bench": "Conflicting-Evidence Benchmark: tool-using agents on conflicting sources in no-network Docker sandboxes with MCP servers and a calibrated LLM judge. Qwen 2.5 7B via Ollama, GPT-4.1 mini judge, Python, pytest.",
 "tile-multicloud": "Multi-Cloud MCP Server: a read-only MCP server for GCP and AWS covering BigQuery, Cloud Run, Cloud Build, Cloud Logging, Athena, ECS, Lambda, CodeBuild, S3 and CloudWatch Logs.",
 "tile-causal": "Causal Inference Agent Benchmark: six Gemini models on survival analysis, staggered difference-in-differences, heterogeneous treatment effects and mixed models, using pandas, statsmodels, lifelines and linearmodels.",
 "tile-complaint": "Hybrid Complaint Risk AI: fine-tuned DistilBERT, calibrated decision layer and review rules, with Amazon Bedrock Nova Lite explanations on ECS Fargate behind CloudFront and WAF.",
 "tile-taxi": "NYC Taxi Demand and Fare Forecasting: end-to-end MLOps with XGBoost, LightGBM, Optuna, MLflow, FastAPI, Streamlit, Docker, Terraform, ECS Fargate, CloudFront and SageMaker monitoring.",
 "h-expertise": "From algorithms to production AI",
 "stack": "Strong foundations, modern AI, production discipline. One: foundations in calculus, linear algebra, probability and statistics, so I can choose the right model. Two: classical machine learning, deep learning and NLP, then I moved to generative and agentic AI. Three: prompt engineering, RAG and semantic search, fine-tuning with SFT, LoRA and QLoRA, multi-agent systems with tools and memory, MCP servers and LLM-as-a-Judge evaluation, and I ship it with production engineering. Four: security and guardrails, observability, evaluation at scale, reliability, latency and cost, and cloud infrastructure as code on AWS and GCP.",
 "h-tech": "Tools & technologies I use",
 "toolbox": "Tools and technologies I use, a logo wall: Generative and agentic AI; ML and data science; data and analytics; Amazon Web Services (AWS) including SageMaker, Lambda, ECS, S3, Glue and Athena; Google Cloud Platform (GCP) including BigQuery, Cloud Run, Cloud Build and Vertex AI; MLOps, security and observability; and languages, frameworks and dev tools.",
 "h-contact": "Get in touch",
 "contact-card": "Let's build something reliable. Open to conversations about Applied AI, ML, GenAI and AI products.",
 "contact-email": "Email me at anandapurva228@gmail.com",
 "contact-whatsapp": "Message me on WhatsApp"
}
