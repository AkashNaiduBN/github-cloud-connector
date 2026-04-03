# GitHub Cloud Connector

## Overview

This project is a simple GitHub Cloud Connector built using FastAPI. It integrates with GitHub APIs using a Personal Access Token (PAT) and exposes REST endpoints for interacting with repositories and issues.

The goal is to demonstrate:

* External API integration
* Authentication handling
* Clean and modular backend design

---

## Features

* Fetch repositories for a user
* List issues from a repository
* Create an issue in a repository

---

## Tech Stack

* Python
* FastAPI
* Requests

---

## Setup Instructions

### 1. Clone the repository

git clone <https://github.com/AkashNaiduBN/github-cloud-connector>

### 2. Create virtual environment

python3 -m venv venv
source venv/bin/activate

### 3. Install dependencies

pip3 install -r requirements.txt

### 4. Configure environment variables

Create a `.env` file:

GITHUB_TOKEN=your_personal_access_token

### 5. Run the application

uvicorn main:app --reload

---

## API Endpoints

### 1. Fetch Repositories

GET /repos/{username}

### 2. List Issues

GET /issues/{owner}/{repo}

### 3. Create Issue

POST /create-issue

Parameters:

* owner: repository owner
* repo: repository name
* title: issue title
* body: issue description

---

## Example Usage

### Fetch Repositories

GET /repos/AkashNaiduBN

### Create Issue

POST /create-issue
owner=AkashNaiduBN
repo=AI-Fitness-Coach
title=Test Issue
body=Created via API

---

## Notes

* Authentication is handled using a GitHub Personal Access Token stored securely in environment variables.
* No sensitive data is hardcoded.
* The code is modular and easy to extend.



