# Lab 1 Step-by-Step Guide: Building Intelligent Knowledge Agents
**Foundation: Foundry IQ Visual Setup Guide**

This guide provides visual instructions for setting up the Foundry IQ Underwriting Demo through the Microsoft Foundry Interface. For automated setup, use the Python scripts in the main lab directory.

## Lab Architecture

![Lab Architecture](images/LabSolutionArchitecture.png)

 Overview of the complete lab architecture showing the logical steps and flow of this lab. 
 
 We will start with creating and downloading the required documents that will be used by the underwriting agent. You can either execute 01_download_public_docs.py , 02_generate_synthetic_submissions.py or use the pdfs and Json files present in the docs and submissions folders in this repository.

## Step 1: Environment Setup

![Environment Setup](images/image1.png)

Go to the Foundry Resource and Launch the portal. Copy and paste the values of  Project endpoint and Project API key into the env file.

## Step 2: Explore Foundry interface

![Document Download](images/image2.png)

Explore the foundry interface by clicking on any of the options below.

## Step 3: Create Knowledgebase from the documents that were uploaded to blob storage

![Demo Data Generation](images/image3.png)

Click on the "Knowledge" link in the left nav menu and then click " Create Knowledgebase". This will take us to an interface to create Knowledgebase from the documents that were uploaded to blob storage

## Step 4: Connect to Azure Storage

![Azure Storage Upload](images/image4.png)

Click the "Azure Blob Storage" option and then click "Connect"

## Step 5: Configure Knowledge Source

![Knowledge Source Creation](images/image5.png)

Enter a Knowledge Source name, Storage account and the container along with the model for embeddings and Chat completions

![Knowledge Base Creation](images/image6.png)

Enter the Knowledge Source name from previous step along with the model and Reterival reasoning effort as shown above

--MISSING a STEP to create an agent

![Agent Knowledge Base Configuration](images/image7.png)

Click on Knowledge and select the Knowledge Source Connection and Knowledgebase that were created.

![MCP Endpoint](images/image8.png)

[Instruction placeholder: Copy the Knowledge Base MCP endpoint URL for project connection setup.]

## Step 6: Configure Project Connection

![Project Connection Setup](images/image9.png)

[Instruction placeholder: Create Foundry project connection to the Knowledge Base MCP endpoint using the configuration script.]

## Step 7: Create Underwriting Agent

![Agent Creation](images/image10.png)

[Instruction placeholder: Navigate to Microsoft Foundry Interface to create a new underwriting agent with KB MCP tool integration.]

![Agent Configuration](images/image1.png)

[Instruction placeholder: Configure agent settings including model deployment and tool requirements for Knowledge Base access.]

## Step 8: Run Demo Queries

![Demo Execution](images/image2.png)

[Instruction placeholder: Execute demo queries through the Python script to test agent functionality and Knowledge Base integration.]

![Results Display](images/image3.png)

[Instruction placeholder: Review agent responses showing citations from Knowledge Base and underwriting analysis results.]

## Verification Steps

![Verification Process](images/image4.png)

[Instruction placeholder: Steps to verify successful setup including agent response quality, citation accuracy, and Knowledge Base connectivity.]

## Troubleshooting Common Issues

![Troubleshooting Guide](images/image5.png)

[Instruction placeholder: Visual guide for resolving common setup issues including authentication problems, connection failures, and configuration errors.]