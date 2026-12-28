# Football Passing Analysis | StatsBomb & Streamlit

Interactive football passing analysis using Python, Streamlit and StatsBomb Open Data.

## Live Application

**[Launch Interactive App](https://football-passing-analysis.streamlit.app/)**

Explore football passing data directly in your browser.

Select a competition, season, match, team and player to visualize individual passing maps and collective passing networks.

## About the Project

This project was developed as part of Module 2, "Data Sources and ETL Techniques in Sport", of my Master's Degree in Artificial Intelligence Applied to Sport.

The objective is to explore how football event data can be extracted, processed and visualized to analyze individual and collective passing performance.

The project consists of two complementary components:

1. **Jupyter Notebook:** An academic analysis of football passing events using StatsBomb Open Data.
2. **Streamlit Application:** An interactive application that allows users to explore passing maps and passing networks across available competitions and matches.

The application was developed as an additional extension of the original academic assignment, transforming the analysis into an interactive tool.

## Project Objectives

- Explore the structure of football event data.
- Extract match, lineup and event information from StatsBomb.
- Process and filter passing events using Python.
- Analyze individual passing performance.
- Visualize successful and unsuccessful passes.
- Construct team passing networks.
- Explore player positioning and passing connections.
- Develop an interactive application for football data visualization.

## Data Source

### StatsBomb Open Data

The project uses publicly available football event data provided by StatsBomb.

StatsBomb Open Data includes information about selected competitions, seasons, matches, lineups and match events.

The analyses focus primarily on passing events, including:

- Pass origin and destination.
- Passing player.
- Receiving player, when available.
- Pass outcome.
- Team and match information.
- Player positioning derived from available event data.

Data availability depends on the competitions and matches included in the open dataset.

**Data provider:** [StatsBomb](https://statsbomb.com/)

**Open dataset:** [StatsBomb Open Data](https://github.com/statsbomb/open-data)

## Project Components

### 1. Jupyter Notebook | Football Passing Analysis

The original academic activity explores football event data using Python.

The workflow includes:

1. Selecting an available competition and season.
2. Retrieving match information.
3. Accessing team lineups and match events.
4. Identifying and filtering passing events.
5. Selecting players for individual analysis.
6. Generating individual passing maps.
7. Constructing collective passing networks.
8. Interpreting the visualizations and discussing their limitations.

The notebook demonstrates the complete analytical process, from accessing external data to generating football-specific visualizations.

**[View Jupyter Notebook](notebooks/actividad_individual_M2.ipynb)**

### 2. Streamlit Application | Interactive Passing Analysis

As an extension of the academic assignment, I developed an interactive application using Streamlit.

The application allows users to explore football passing data without manually modifying or executing notebook cells.

#### Interactive Selection

Users can select:

- Competition.
- Season.
- Match.
- Team.
- Player.

The available options depend on the StatsBomb Open Data dataset.

#### Individual Passing Maps

The application generates passing maps for selected players.

The visualization distinguishes between:

- **Green:** Completed passes.
- **Red:** Unsuccessful passes.

It also provides individual passing statistics:

- Total passes.
- Completed passes.
- Pass completion percentage.

These visualizations help explore passing distribution, direction and execution.

#### Team Passing Networks

The application also generates collective passing networks.

These visualizations represent:

- Average player positions derived from passing events.
- Connections between players.
- Passing frequency between connected players.
- Player involvement in passing sequences.

The network uses:

- **Nodes:** Players represented at their calculated average positions.
- **Node sizes:** Based on the volume of completed passes with an identified recipient.
- **Connections:** Passing relationships between players.
- **Line thickness:** Based on the frequency of passing connections.

These networks provide a visual representation of collective passing relationships and team structure.

They should be interpreted as descriptive representations of the available passing events, rather than complete tactical positioning models.

**[View Streamlit Application Code](app/app.py)**

## Technologies & Tools

The project uses:

- Python
- Jupyter Notebook
- Streamlit
- StatsBomb Open Data
- Pandas
- Matplotlib
- mplsoccer
- REST-based data access
- GitHub

The Python dependencies required for the project are listed in `requirements.txt`.

## Repository Structure

```text
football-passing-analysis/
|
|-- README.md
|-- requirements.txt
|-- .gitignore
|
|-- app/
|   |-- app.py
|
|-- notebooks/
    |-- actividad_individual_M2.ipynb
```

## How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/maariocalderon/football-passing-analysis.git
cd football-passing-analysis
```

### 2. Install Dependencies

Python and pip must be installed.

Install the project dependencies:

```bash
python -m pip install -r requirements.txt
```

Using a Python virtual environment is recommended to avoid dependency conflicts.

### 3. Run the Streamlit Application

From the repository root, execute:

```bash
python -m streamlit run app/app.py
```

Streamlit will start a local server and provide a URL for accessing the application through a web browser.

The application requires an internet connection to retrieve available StatsBomb data.

### 4. Explore the Jupyter Notebook

Open:

```text
notebooks/actividad_individual_M2.ipynb
```

Use Jupyter Notebook or Visual Studio Code with Jupyter support.

Execute the cells in their original order to reproduce the analytical workflow.

Data retrieval requires an internet connection.

## Data Processing & Visualization

The analytical workflow follows these general stages:

**1. Data Extraction**

Retrieve available competition, match, lineup and event information from StatsBomb.

**2. Data Preparation**

Filter relevant passing events and organize the information required for analysis.

**3. Individual Analysis**

Calculate passing statistics and visualize the spatial distribution of passes.

**4. Collective Analysis**

Aggregate passing relationships between players and calculate representative positions.

**5. Visualization**

Generate football pitch visualizations and passing networks using Python.

**6. Interactive Exploration**

Use Streamlit to allow users to change selections and explore the resulting visualizations.

## Limitations

Several considerations are important when interpreting the results:

- StatsBomb Open Data covers selected competitions and seasons rather than all professional football matches.
- Data availability varies across competitions and matches.
- Some events may not contain all the information required for a particular visualization.
- Passing networks summarize recorded passing relationships and do not represent every tactical movement.
- Average player positions derived from passing events are not equivalent to continuous player-tracking positions.
- Passing accuracy alone does not fully describe the tactical value or difficulty of a pass.
- Application performance depends partly on data retrieval and processing times.

The application is an academic and exploratory analytical tool, not a validated professional performance evaluation system.

## Potential Applications

The techniques explored in this project can support:

- Individual passing analysis.
- Team passing structure analysis.
- Match analysis.
- Opponent analysis.
- Tactical visualization.
- Football data exploration.
- Development of interactive sports analytics tools.

The project also demonstrates how a Python analysis can be extended into a user-facing application.

## Project Context

This project was originally developed for educational purposes as part of my Master's Degree in Artificial Intelligence Applied to Sport.

The Jupyter notebook contains the individual academic assignment, while the Streamlit application represents an additional practical development.

The project is not affiliated with StatsBomb or any of the football clubs represented in the dataset.

## Data Attribution

Football event data is provided by StatsBomb Open Data.

Data source:
https://github.com/statsbomb/open-data

StatsBomb retains the rights associated with its data. Users should consult the provider's licensing and attribution requirements before redistributing or reusing the dataset.

## Author

Mario Calderón

Industrial Engineer | Data Analytics | Artificial Intelligence Applied to Sport
