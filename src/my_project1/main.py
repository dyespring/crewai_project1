#!/usr/bin/env python
# src/latest_ai_development/main.py
import sys
from my_project1.crew import LatestAiDevelopmentCrew

def run():
  """
  Run the crew.
  """
  inputs = {
    'topic': 'Latest AI development',
  }
  LatestAiDevelopmentCrew().crew().kickoff(inputs=inputs)