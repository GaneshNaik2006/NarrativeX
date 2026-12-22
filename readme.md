
# NarrativeX
### AI-Powered Long-Form Story Generation

**Generate stories. Preserve memories. Maintain consistency.**

NarrativeX is an AI-powered long-form story generation system designed to generate coherent stories scene by scene while maintaining continuity across the entire narrative.

Unlike traditional approaches that generate an entire story in a single LLM request, NarrativeX follows a structured generation pipeline involving collaborative story planning, persistent memory management, state extraction, transition validation, and consistency checking.

The system combines the creative capabilities of Large Language Models (LLMs) with structured memory and rule-based validation to reduce contradictions and maintain story continuity.

---

# 1. Project Objectives

The primary objectives of NarrativeX are:

- Generate long-form stories one scene at a time.
- Allow users to collaboratively develop story blueprints with AI.
- Maintain persistent memory of characters, relationships, events, and world facts.
- Extract important state changes from every generated scene.
- Validate scene transitions and detect potential story inconsistencies.
- Automatically revise scenes when validation fails.
- Save and resume stories across multiple sessions.
- Archive previous story versions when the approved blueprint is fundamentally revised.

---

# 2. System Architecture

NarrativeX follows a modular architecture that separates story planning, LLM communication, scene generation, state management, validation, and persistent memory.

The architecture consists of five major layers:

1. User Interaction Layer
2. Application Orchestration Layer
3. AI and Generation Layer
4. State and Validation Layer
5. Persistent Storage Layer

## 2.1 High-Level System Architecture

The following diagram illustrates how the different layers and components interact with each other.

```mermaid
flowchart TB

    U["User"]

    subgraph UI["1. User Interaction Layer"]
        CLI["Command Line Interface<br/>main.py"]
        INPUT["Story Input"]
        REVIEW["Blueprint Review"]
    end

    subgraph APP["2. Application Orchestration Layer"]
        SESSION["Story Session Manager"]
        AGENT["Narrative Agent"]
        PLAN["Story Planner"]
    end

    subgraph AI["3. AI and Generation Layer"]
        CLIENT["LLM Client"]
        CONTEXT["Context Builder"]
        GENERATOR["Scene Generator"]
        EXTRACTOR["State Extractor"]
        REVISION["Scene Revision"]
    end

    subgraph VALIDATION["4. State and Validation Layer"]
        TRANSITION["Transition Manager<br/>Rule-Based Checks"]
        CONSISTENCY["Consistency Validator<br/>LLM-Based Checks"]
        UPDATER["Memory Updater"]
    end

    subgraph STORAGE["5. Persistent Storage Layer"]
        MEMORY["Story Memory<br/>JSON Files"]
        ARCHIVE["Archived Story Versions"]
    end

    LLM["OpenRouter<br/>Selected LLM"]

    U --> CLI
    CLI --> INPUT
    INPUT --> PLAN
    PLAN --> CLIENT
    CLIENT <--> LLM
    PLAN --> REVIEW

    REVIEW -->|Approved| SESSION
    REVIEW -->|Changes| PLAN

    SESSION --> MEMORY
    CLI --> AGENT

    AGENT --> CONTEXT
    MEMORY --> CONTEXT
    CONTEXT --> GENERATOR
    GENERATOR --> CLIENT
    GENERATOR --> EXTRACTOR
    EXTRACTOR --> CLIENT
    EXTRACTOR --> TRANSITION

    TRANSITION -->|Invalid| REVISION
    TRANSITION -->|Valid| CONSISTENCY

    CONSISTENCY --> CLIENT
    CONSISTENCY -->|Inconsistent| REVISION
    REVISION --> CLIENT
    REVISION --> EXTRACTOR

    CONSISTENCY -->|Consistent| UPDATER
    UPDATER --> MEMORY
    MEMORY --> CONTEXT

    CLI -->|Blueprint Revision| PLAN
    PLAN -->|Approved New Blueprint| ARCHIVE
    ARCHIVE --> MEMORY
```

## 2.2 Internal Scene Generation Architecture

The Narrative Agent controls the complete scene-generation pipeline.

Each generated scene passes through state extraction and validation before being added to persistent memory.

```mermaid
flowchart TD

    A["Start Scene Generation"] --> B["Retrieve Story Memory"]
    B --> C["Context Builder"]
    C --> D["Scene Generator"]
    D --> E["Generated Scene"]

    E --> F["State Extractor"]
    F --> G["Structured State JSON"]

    G --> H["Transition Manager"]

    H -->|Invalid| R["Revise Scene"]
    H -->|Valid| I["Consistency Validator"]

    I -->|Inconsistent| R
    I -->|Consistent| J["Memory Updater"]

    R --> F

    J --> K["Update JSON Story Memory"]
    K --> L{"More Scenes Requested?"}

    L -->|Yes| B
    L -->|No| M["Finish Generation"]
```

### Scene Generation Process

1. Context Builder retrieves the current story blueprint and memory.
2. Scene Generator generates the next scene using the LLM.
3. State Extractor identifies important changes in the generated scene.
4. Transition Manager performs rule-based checks on the extracted state.
5. Consistency Validator evaluates the scene against established story information.
6. If validation fails, the Narrative Agent attempts scene revision.
7. If validation succeeds, Memory Updater saves the scene and updates story memory.
8. Updated memory becomes the context for the next scene.

## 2.3 Story Revision and Restart Architecture

NarrativeX supports complete story replanning.

When a user approves a fundamentally revised blueprint, the previous story is archived and the active story memory is reset.

```mermaid
flowchart TD

    A["Existing Story"] --> B["User Requests Blueprint Changes"]
    B --> C["Story Planner"]
    C --> D["Generate Revised Blueprint"]
    D --> E{"User Approval?"}

    E -->|Request More Changes| C
    E -->|Cancel| F["Keep Existing Story"]
    E -->|Approve| G["Archive Previous Story Memory"]

    G --> H["Preserve Blueprint History"]
    H --> I["Reset Active Story Memory"]

    I --> J["Save Revised Blueprint"]
    J --> K["Clear Old Scenes and State"]
    K --> L["Restart Scene Generation"]
    L --> M["Generate Scene 1"]
```

---

# 3. Complete Project Workflow

NarrativeX follows a structured workflow from initial user input to final story generation.

## Step 1: Story Creation

The user starts the application and chooses to create a new story.

The system collects the user's story idea and sends it to the Story Planner.

The LLM generates a structured blueprint containing:

- Story title
- Genre
- Main characters
- Setting
- Central conflict
- Major plot points
- Proposed ending

The user reviews the blueprint and can request modifications before approving it.

## Step 2: Story Session Initialization

After blueprint approval, the Story Session Manager creates a unique story ID.

A separate JSON file is created for each story to maintain independent story memory.

## Step 3: Context Building

Before generating a scene, the Context Builder retrieves:

- Approved story blueprint
- Existing characters
- Relationships
- Important events
- World facts
- Previously generated scenes

This information is provided to the Scene Generator as context.

## Step 4: Scene Generation

The Scene Generator sends the blueprint and current context to the LLM.

The LLM generates one scene at a time.

The generated scene is not immediately saved. It must first pass the validation pipeline.

## Step 5: State Extraction

The State Extractor analyzes the generated scene and identifies important changes.

It extracts:

- New characters
- New relationships
- New events
- New world facts
- Updates to existing characters

The extracted information is returned in structured JSON format.

## Step 6: Transition Validation

The Transition Manager checks whether the extracted state follows the defined structural and logical rules.

It checks for missing information, duplicate characters, and invalid character updates.

## Step 7: Consistency Validation

The Consistency Validator evaluates the generated scene against the approved blueprint and existing story memory.

It identifies potential contradictions involving established characters, events, relationships, and world facts.

## Step 8: Scene Revision

If validation fails, the Narrative Agent attempts to revise the scene.

The revised scene goes through the validation pipeline again.

If validation succeeds, the scene is accepted.

If correction attempts are exhausted, the user can provide feedback or the generation process can stop.

## Step 9: Memory Update

After successful validation, the Memory Updater:

- Adds newly introduced characters.
- Updates existing character information.
- Stores new relationships and events.
- Adds new world facts.
- Saves the accepted scene.
- Updates scene metadata.

The updated memory becomes the context for the next scene.

## Step 10: Story Resumption and Blueprint Revision

Users can exit and resume previously saved stories.

If a user approves a fundamentally revised blueprint, NarrativeX archives the previous story state and resets the active story memory.

The revised story then starts generating from Scene 1.

---

# 4. Project Structure

```text
NarrativeX/
│
├── main.py
├── config.py
├── .env
├── .gitignore
│
├── llm/
│   ├── __init__.py
│   └── llm_client.py
│
├── story/
│   ├── __init__.py
│   ├── story_input.py
│   ├── Story_Planner.py
│   ├── plan_review.py
│   └── session_manager.py
│
├── memory/
│   ├── __init__.py
│   ├── memory_manager.py
│   └── memory_updater.py
│
├── context/
│   ├── __init__.py
│   └── context_builder.py
│
├── generation/
│   ├── __init__.py
│   └── scene_generator.py
│
├── state/
│   ├── __init__.py
│   ├── state_extractor.py
│   └── transition_manager.py
│
├── validation/
│   ├── __init__.py
│   └── consistency_validator.py
│
├── agent/
│   ├── __init__.py
│   └── narrative_agent.py
│
└── data/
    └── stories/
        ├── story_xxxxxxxx.json
        └── archives/
```

---

# 5. Module Responsibilities

| Module | Responsibility |
|---|---|
| `main.py` | Main application controller and user interaction. |
| `config.py` | Loads and validates application configuration. |
| `llm_client.py` | Handles communication with the selected LLM through OpenRouter. |
| `story_input.py` | Collects the user's initial story idea. |
| `Story_Planner.py` | Generates and revises structured story blueprints. |
| `plan_review.py` | Handles user approval and blueprint feedback. |
| `session_manager.py` | Creates, loads, and lists story sessions. |
| `memory_manager.py` | Manages persistent story memory. |
| `memory_updater.py` | Updates memory after successful scene validation. |
| `context_builder.py` | Builds the context required for scene generation. |
| `scene_generator.py` | Generates individual scenes using the LLM. |
| `state_extractor.py` | Extracts structured story-state changes from generated scenes. |
| `transition_manager.py` | Performs rule-based checks on extracted state changes. |
| `consistency_validator.py` | Evaluates potential contradictions in generated scenes. |
| `narrative_agent.py` | Coordinates generation, validation, revision, and memory updates. |

---

# 6. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| OpenRouter | LLM API gateway |
| Open-weight LLMs | Story planning, generation, state extraction, and semantic validation |
| OpenAI Python SDK | Communication with OpenRouter's compatible API |
| JSON | Persistent story memory storage |
| Python-dotenv | Environment variable management |

---

# 7. Application Features

| Feature | Description |
|---|---|
| Collaborative Story Planning | Users and AI develop the story blueprint together. |
| Scene-by-Scene Generation | Generates individual scenes using existing story context. |
| Persistent Memory | Maintains structured information across sessions. |
| State Extraction | Converts narrative changes into structured information. |
| Transition Validation | Checks the validity of extracted state changes. |
| Consistency Validation | Evaluates potential contradictions in generated scenes. |
| Automatic Scene Revision | Attempts to correct scenes that fail validation. |
| Story Session Management | Supports creating and resuming multiple stories. |
| Blueprint Revision | Allows users to change the overall story direction. |
| Story Archiving | Preserves previous story data when restarting from a revised blueprint. |

---

# 8. Key Design Concept: Neuro-Symbolic Approach

NarrativeX combines two complementary approaches.

## Neural Component

The LLM handles creative and language-intensive tasks, including:

- Story planning
- Scene generation
- State extraction
- Semantic consistency evaluation
- Scene revision

## Symbolic Component

Python-based logic handles structured operations and explicit rules, including:

- Character existence checks
- Duplicate detection
- Required-field validation
- State transition validation
- Persistent memory updates
- Scene numbering

By combining these approaches, NarrativeX aims to balance creative generation with structured story management.

---

# 9. Installation and Setup

## Prerequisites

- Python 3.10 or later
- An OpenRouter API key
- Internet connection

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/NarrativeX.git
cd NarrativeX
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Activate it on macOS/Linux:

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install openai python-dotenv
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root directory.

```env
OPENROUTER_API_KEY=your_openrouter_api_key
OPENROUTER_MODEL=your_selected_model_id
```

Replace the values with your actual OpenRouter credentials and selected model ID.

**Important:** Never commit your API key or `.env` file to GitHub.

### Step 5: Run NarrativeX

```bash
python main.py
```

---

# 10. Example Application Workflow

```text
================================
       WELCOME TO NARRATIVEX
================================

===== MAIN MENU =====

1. Create a new story
2. Continue an existing story
3. Exit
```

After creating or loading a story:

```text
===== STORY ACTIONS =====

1. Generate scenes
2. Edit story blueprint
3. View current blueprint
4. Exit story
```

During scene generation:

```text
===== GENERATING SCENE 1 =====

Validating generated scene...

Scene passed all validations!

Scene 1 saved to memory.
```

The process continues until the requested number of scenes has been generated or generation is stopped.

---

# 11. Future Improvements

- Web-based user interface using React.
- FastAPI backend integration.
- More advanced long-term memory retrieval.
- Improved character and relationship tracking.
- More reliable semantic consistency evaluation.
- Story version browsing and restoration.
- Enhanced API error handling and retry mechanisms.
- Support for larger stories and longer narratives.

---

# 12. Development Status

NarrativeX currently has a command-line-based prototype implementing the core story generation pipeline.

The main backend components have been developed and individually tested. Further integration testing and reliability improvements are ongoing.

The next development phase focuses on transitioning from the CLI to a web-based application.

---

