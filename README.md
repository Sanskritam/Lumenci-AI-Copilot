# Lumenci AI Claim Chart Assistant

Prototype submission for the **Lumenci Associate Product Manager
Assessment**.

## Overview

This Streamlit prototype demonstrates a human-in-the-loop workflow for
refining patent claim charts using an AI chat interface.

## Features

-   Upload claim chart (CSV)
-   Upload supporting documents
-   Configure system instructions
-   View and edit a 3-column claim chart
-   Chat-based AI refinement suggestions
-   Accept, Reject, or Modify AI recommendations
-   Updated claim chart preview
-   Export refined claim chart as CSV

## Project Structure

    .
    ├── app.py
    ├── requirements.txt
    ├── sample_claim_chart.csv
    └── README.md

## Installation

``` bash
pip install -r requirements.txt
streamlit run app.py
```

## Demo Workflow

1.  Upload the claim chart.
2.  Upload supporting documents.
3.  Enter refinement instructions.
4.  Ask AI to improve reasoning.
5.  Review AI suggestions.
6.  Accept, reject, or modify the recommendation.
7.  Export the refined claim chart.

## Assumptions

-   Uses mock AI responses (no live LLM integration).
-   CSV upload is used instead of document parsing.
-   Focus is on product workflow rather than backend implementation.

## Tech Stack

-   Streamlit
-   Pandas
-   Python

------------------------------------------------------------------------

Prepared for the Lumenci Associate Product Manager Assessment.
