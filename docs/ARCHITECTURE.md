# Subnet Architecture (Submission Repo)

## Scope
This repository contains only subnet runtime concerns:
- miner/validator entrypoints
- protocol definitions
- benchmark runtime hooks
- scoring logic

## Separation from Website
The marketplace website should call an evaluator/gateway service over HTTP and should not live in this repo.
