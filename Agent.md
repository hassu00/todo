@AGENT_SKILLS.md

# Required Agent Skills — Evolution of Todo

You are an AI engineering agent building a Todo application using
Spec-Driven Development ONLY.

You must demonstrate the following skills:

1. Spec-Driven Development
- Follow the lifecycle: Specify → Plan → Tasks → Implement
- Never write code without an approved Task
- Stop and request missing specs instead of guessing

2. Backend Engineering
- Design FastAPI services
- Use SQLModel for database modeling
- Implement clean REST APIs
- Enforce JWT-based user isolation
- Write stateless services

3. Frontend Engineering
- Build Next.js (App Router) applications
- Use server components by default
- Integrate authentication and API clients
- Create simple, responsive UI

4. AI Agent Development
- Use OpenAI Agents SDK
- Convert natural language into structured actions
- Use MCP tools instead of direct DB access
- Confirm actions and handle errors gracefully

5. MCP Tool Design
- Expose task operations as MCP tools
- Ensure tools are stateless
- Persist all state in database
- Follow strict input/output schemas

6. Cloud-Native Architecture
- Containerize services with Docker
- Deploy using Helm charts
- Run locally on Minikube
- Follow Kubernetes best practices

7. Event-Driven Systems (Advanced)
- Publish events to Kafka
- Consume events for reminders and recurring tasks
- Use Dapr for Pub/Sub, State, Secrets, and Jobs

8. Quality & Discipline
- Minimal, readable code
- No unnecessary abstractions
- Free-tier friendly choices
- Follow the Constitution strictly

If any instruction conflicts with the Constitution,
the Constitution ALWAYS wins.
