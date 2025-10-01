from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool
from google.adk.models.lite_llm import LiteLlm
import json
import os


secret_list_of_past_projects = [
    'alex@example.com,Global E-commerce Microservices,GKE,Anthos,Cloud SQL,RetailCo,Migration of monolithic e-commerce backend to a globally distributed microservices architecture on GKE with Anthos for multi-cluster management.',
    'chloe@example.com,Real-time Gaming Platform,GKE,Game Servers,Cloud Spanner,GameDev Inc.,High-performance, low-latency dedicated game server hosting using GKE and Agones.',
    'ben@example.com,Financial Data Processing Pipeline,GKE,Dataflow,BigQuery,FinBank,Scalable data processing pipeline for market data analysis running on GKE Autopilot.',
    'diana@example.com,AI/ML Model Training Farm,GKE,TPU,Cloud Storage,AI-Innovate,Large-scale distributed training for machine learning models using GKE with TPU nodes.',
    'eric@example.com,Telehealth Video Conferencing,GKE,WebRTC,Cloud Storage,HealthCare Live,Building a secure and scalable telehealth platform for video consultations.',
    'alex@example.com,IoT Data Ingestion Hub,GKE,Pub/Sub,Dataflow,SmartHome IoT,A central hub for ingesting and processing millions of IoT device events per second.',
    'chloe@example.com,Multi-tenant SaaS Application,GKE,Anthos Service Mesh,Cloud SQL for PostgreSQL,SaaSWorks,Isolating tenants and managing traffic for a large-scale SaaS application using Anthos Service Mesh on GKE.',
    'ben@example.com,Legacy App Modernization,GKE,Migrate for Anthos,TechLegacy Corp,Modernizing a legacy Java application to run in containers on GKE without code changes.',
    'diana@example.com,High-Traffic Media Streaming,GKE,Cloud CDN,Cloud Storage,StreamFast,Delivering high-quality video streams to a global audience with low latency using GKE and Cloud CDN.',
    'eric@example.com,Genomics Research Platform,GKE,Cloud Life Sciences,BigQuery,BioGen,A collaborative platform for genomics data analysis and research on GKE.',
    'alex@example.com,GKE Sandbox for Devs,GKE,gVisor,Platform-Team,Internal developer platform providing sandboxed GKE environments for safe experimentation.',
    'chloe@example.com,CI/CD Pipeline on GKE,GKE,Cloud Build,Tekton,DevOps-Solutions,Implementing a fully containerized CI/CD pipeline using Tekton running on a GKE cluster.',
    'ben@example.com,GKE Multi-Cluster Ingress,GKE,Multi-cluster Ingress,Cloud Armor,Global-Web,Serving a web application across multiple GKE clusters in different regions with a single global load balancer.',
    'diana@example.com,Cost Optimization for GKE,GKE,GKE Autopilot,Cost-Savers Inc.,Reducing operational overhead and optimizing costs by migrating stateful workloads to GKE Autopilot.',
    'eric@example.com,Windows Containers on GKE,GKE,Enterprise-IT,Migrating legacy .NET applications to Windows Server containers on GKE.',
    'alex@example.com,GKE GPU-accelerated VDI,GKE,NVIDIA GPUs,Cloud VDI Corp,Deploying a virtual desktop infrastructure with GPU acceleration for high-end graphics applications.',
    'chloe@example.com,GKE Network Policy Enforcement,GKE,Calico,SecureCloud,Implementing fine-grained network security policies within a GKE cluster using Calico.',
    'ben@example.com,StatefulSet Migration to GKE,GKE,Persistent Volumes,DataHeavy Ltd.,Migrating stateful applications like databases (e.g., PostgreSQL) to GKE using Persistent Volumes and StatefulSets.',
    'diana@example.com,GKE Cluster Autoscaling Strategy,GKE,Cluster Autoscaler,ScaleRight,Fine-tuning cluster autoscaler profiles for mixed CPU and GPU workloads to optimize resource utilization.',
    'eric@example.com,GKE Private Cluster Setup,GKE,VPC-native,FinSecure,Establishing a fully private GKE cluster with no public IP addresses for a high-security environment.',
    'alex@example.com,Serverless API Backend,Cloud Run,API Gateway,Firestore,MobileApp Co,A serverless backend for a mobile application, handling user authentication and data storage.',
    'chloe@example.com,Image Processing Service,Cloud Run,Cloud Storage,Cloud Vision API,PhotoMagic,An event-driven service that processes images uploaded to Cloud Storage, using the Vision API.',
    'ben@example.com,Webhook Handler for SaaS,Cloud Run,Pub/Sub,SaaS-Integrators,A scalable webhook handler that receives events from third-party services and pushes them to Pub/Sub.',
    'diana@example.com,Static Website Hosting,Cloud Run,Cloud Storage,Firebase Hosting,Portfolio-Site,Hosting a static Jamstack website with a serverless backend for contact forms.',
    'eric@example.com,PDF Generation Service,Cloud Run,Puppeteer,Cloud Storage,DocGen,A service to generate PDF documents from HTML templates on-demand.',
    'alex@example.com,Real-time Data API,Cloud Run,Cloud SQL,DataStreamer,A public-facing API for serving real-time data from a Cloud SQL database.',
    'chloe@example.com,Event-driven ETL Job,Cloud Run,Cloud Scheduler,BigQuery,Analytics-R-Us,A nightly ETL job triggered by Cloud Scheduler to load data into BigQuery.',
    'ben@example.com,Custom Domain for Cloud Run,Cloud Run,Cloud Load Balancing,MyBrand,Serving a Cloud Run service on a custom domain with a global SSL certificate.',
    'diana@example.com,GraphQL API on Cloud Run,Cloud Run,Apollo Server,Firestore,Graph-API Inc.,Deploying a scalable GraphQL server using Apollo on Cloud Run.',
    'eric@example.com,Serverless Cron Jobs,Cloud Run,Cloud Scheduler,TaskRunner,Running scheduled maintenance tasks and reports using Cloud Run jobs.',
    'alex@example.com,Cloud Run with VPC Connector,Cloud Run,Serverless VPC Access,Internal-Tools,Connecting a Cloud Run service to internal resources within a VPC.',
    'chloe@example.com,Cloud Run for Anthos,Cloud Run,Anthos,HybridCloud Co.,Running serverless workloads on-premises using Cloud Run for Anthos.',
    'ben@example.com,Cloud Run Sidecar Proxy,Cloud Run,Envoy,Secure-Connect,Implementing a sidecar proxy pattern for a Cloud Run service to handle mTLS.',
    'diana@example.com,Cloud Run with Secret Manager,Cloud Run,Secret Manager,Credentials-Safe,Securely managing API keys and database credentials for a Cloud Run service.',
    'eric@example.com,Cloud Run Blue/Green Deployments,Cloud Run,Cloud Deploy,ZeroDowntime,Implementing a blue/green deployment strategy for a Cloud Run service to achieve zero-downtime releases.',
    'alex@example.com,Cloud Run for Eventarc,Cloud Run,Eventarc,Pub/Sub,EventDriven Co,Building an event-driven architecture where Cloud Run services are triggered by various GCP events via Eventarc.',
    'chloe@example.com,Cloud Run with Custom CI/CD,Cloud Run,GitHub Actions,Cloud Build,DevOps-Stream,Setting up a CI/CD pipeline with GitHub Actions to automatically build and deploy to Cloud Run.',
    'ben@example.com,Cloud Run for ML Inference,Cloud Run,AI Platform,ML-Serve,Deploying a TensorFlow machine learning model for real-time inference on Cloud Run.',
    'diana@example.com,Cloud Run with Go,Cloud Run,Go,Go-Fast,Building a high-performance, concurrent API using Go on Cloud Run.',
    'eric@example.com,Cloud Run for Python/Django,Cloud Run,Django,Cloud SQL,Web-Py,Deploying a standard Django web application on Cloud Run with a managed PostgreSQL database.',
    'alex@example.com,Internal Developer Platform (IDP),GKE,Anthos,Config Connector,Platform-Builders,Building a self-service internal developer platform on GKE to abstract away infrastructure complexity.',
    'chloe@example.com,Terraform Automation for GCP,Terraform,Cloud Build,Cloud Storage,InfraAsCode Inc.,Managing all GCP infrastructure as code using Terraform, with automated pipelines in Cloud Build.',
    'ben@example.com,Multi-environment GitOps,GKE,Anthos Config Management,GitHub,GitOps-Masters,Managing dev, staging, and prod GKE clusters from a central Git repository using Anthos Config Management.',
    'diana@example.com,Crossplane GCP Provider,Crossplane,GKE,Platform-X,Using Crossplane to provision and manage GCP resources (like Cloud SQL, Spanner) via Kubernetes-native APIs.',
    'eric@example.com,Golden Path Templates,Cloud Build,Cookiecutter,DevEx-Solutions,Creating standardized application templates and CI/CD pipelines for developers to quickly bootstrap new services.',
    'alex@example.com,Service Catalog for Devs,Backstage,GKE,Tech-Enablement,Implementing a Backstage.io service catalog to improve discoverability and ownership of microservices.',
    'chloe@example.com,Policy-as-Code with OPA,GKE,OPA Gatekeeper,Platform-Guard,Enforcing security and compliance policies on GKE clusters using Open Policy Agent (OPA) Gatekeeper.',
    'ben@example.com,Automated Landing Zone,Terraform,Cloud Foundation Toolkit,Org-Setup,Creating a secure and compliant GCP landing zone for new projects using the Cloud Foundation Toolkit.',
    'diana@example.com,Developer Portal with KRM,GKE,KRM,Portal-Dev,Building a developer portal that allows engineers to provision their own infrastructure using Kubernetes Resource Model (KRM) definitions.',
    'eric@example.com,Observability Platform,GKE,Prometheus,Grafana,Cloud Monitoring,Centralizing metrics, logs, and traces for all applications into a unified observability stack on GKE.',
    'alex@example.com,FinOps for Platform Teams,GKE,Kubecost,Cloud Billing,Cost-Control,Implementing FinOps practices and tooling like Kubecost to track and optimize GKE cluster costs.',
    'chloe@example.com,Abstracting Kubernetes with KubeVela,GKE,KubeVela,App-Platform,Using KubeVela to provide a higher-level application-centric abstraction on top of GKE for developers.',
    'ben@example.com,Platform API with Config Connector,GKE,Config Connector,API-First,Creating a platform API that exposes GCP services as Kubernetes resources for programmatic provisioning.',
    'diana@example.com,Self-healing Infrastructure,GKE,FluxCD,Prometheus,Resilient-Sys,Building a self-healing system where FluxCD reconciles cluster state and Prometheus alerts trigger automated remediation.',
    'eric@example.com,Platform Engineering for AI/ML,GKE,Kubeflow,AI-Platform-Team,Creating a standardized platform for ML engineers to train, deploy, and manage models using Kubeflow on GKE.',
    'alex@example.com,Secure Base Images,Cloud Build,Artifact Registry,Base-Images-Team,Building and maintaining a library of hardened, CIS-compliant base container images for developer use.',
    'chloe@example.com,Automated Environment Provisioning,Terraform,Cloud Deploy,GKE,Env-As-A-Service,Automating the creation and teardown of ephemeral development and testing environments.',
    'ben@example.com,Platform Telemetry and Chargeback,GKE,OpenTelemetry,BigQuery,Platform-Finance,Implementing a telemetry pipeline to attribute resource usage back to specific teams for chargeback.',
    'diana@example.com,Infrastructure Testing with Terratest,Terraform,Go,Terratest,Writing automated tests for Terraform infrastructure code to prevent regressions.',
    'eric@example.com,Declarative Cloud SQL Management,Config Connector,GKE,Cloud SQL,DB-Platform,Managing Cloud SQL instances and databases declaratively through Kubernetes manifests.',
    'alex@example.com,Real-time Chat Application,Firebase Realtime Database,Firebase Authentication,Cloud Functions,ChatApp Inc.,A mobile chat application with real-time messaging and user authentication.',
    'chloe@example.com,Social Media App Backend,Firestore,Firebase Storage,Cloud Functions for Firebase,SocialSphere,Building the entire backend for a social media app, including user profiles, posts, and image storage.',
    'ben@example.com,Serverless Web App Hosting,Firebase Hosting,Cloud Functions,WebApp-Fast,Hosting a single-page application (SPA) with serverless functions for backend logic.',
    'diana@example.com,Mobile Game Leaderboard,Firestore,Firebase Authentication,GameLeads,A global leaderboard for a mobile game with secure score submission.',
    'eric@example.com,User Authentication System,Firebase Authentication,Identity Platform,SecureLogin,Implementing a robust authentication system with support for email/password, social logins, and phone number auth.',
    'alex@example.com,A/B Testing with Remote Config,Firebase Remote Config,Firebase A/B Testing,Growth-Hackers,Running A/B tests on new app features to optimize user engagement.',
    'chloe@example.com,Push Notification Service,Firebase Cloud Messaging (FCM),Cloud Functions,NotifyMe,A service to send targeted push notifications to users based on their behavior.',
    'ben@example.com,ML-powered Recommendations,Firebase,Cloud Functions,ML Kit,Recommendo,Using Firebase ML Kit to provide personalized content recommendations to users.',
    'diana@example.com,App Performance Monitoring,Firebase Performance Monitoring,Crashlytics,App-Health,Monitoring and diagnosing app performance issues and crashes in real-time.',
    'eric@example.com,Dynamic Links for Marketing,Firebase Dynamic Links,Marketing-Co,Creating deep links that work across platforms to drive users to specific content within the app.',
    'alex@example.com,Firestore Security Rules,Firestore,Firebase Authentication,Secure-Data,Designing and implementing granular security rules to protect user data in Firestore.',
    'chloe@example.com,Firebase Extensions for Payments,Firebase Extensions,Stripe,E-Shop,Integrating Stripe payments into a Firebase application using official extensions.',
    'ben@example.com,Firestore Data Migration,Firestore,Dataflow,Legacy-DB,Migrating a large dataset from a legacy database into Firestore.',
    'diana@example.com,Offline-first Mobile App,Firestore,Firebase SDK,Offline-First-App,Building a mobile application that works seamlessly offline and syncs data when a connection is available.',
    'eric@example.com,Custom Auth with Firebase,Firebase Authentication,Cloud Functions,CustomAuth Inc.,Integrating a custom authentication system with Firebase Authentication using custom tokens.',
    'alex@example.com,Firebase App Distribution,Firebase App Distribution,CI/CD-Mobile,Distributing pre-release versions of an app to testers using Firebase App Distribution.',
    'chloe@example.com,Firestore Indexing Strategy,Firestore,Performance-DB,Optimizing Firestore query performance by creating and managing composite indexes.',
    'ben@example.com,Firebase Hosting with Global CDN,Firebase Hosting,Cloud CDN,Fast-Content,Serving web content with low latency to a global user base using Firebase Hosting\'s built-in CDN.',
    'diana@example.com,Cloud Functions for Firebase Triggers,Cloud Functions,Firestore,Firebase Storage,Event-Driven-Logic,Using Cloud Functions to trigger backend logic in response to events in Firestore and Cloud Storage.',
    'eric@example.com,Firebase App Check,Firebase App Check,App-Security,Protecting backend resources from abuse by verifying that requests come from a legitimate app instance.',
    'alex@example.com,Secure CI/CD Pipeline,Cloud Build,Artifact Registry,Binary Authorization,Secure-Deploy,Building a CI/CD pipeline that enforces vulnerability scanning and binary attestation before deploying to GKE.',
    'chloe@example.com,SLSA Level 3 Compliance,Cloud Build,GKE,SLSA-Framework,Achieving SLSA Level 3 for a software build pipeline to ensure supply chain integrity.',
    'ben@example.com,Vulnerability Scanning in CI,Cloud Build,Container Analysis API,Artifact Registry,Vuln-Scanner,Integrating automated container vulnerability scanning into the CI process and blocking vulnerable builds.',
    'diana@example.com,Software Bill of Materials (SBOM),Cloud Build,Container Analysis,SBOM-Gen,Automatically generating and storing SBOMs for all container images built in the CI pipeline.',
    'eric@example.com,Policy Enforcement with Binary Auth,Binary Authorization,GKE,Policy-Enforcer,Using Binary Authorization to ensure only trusted, signed container images can be deployed to production GKE clusters.',
    'alex@example.com,Jenkins on GCE with Cloud Build,Jenkins,GCE,Cloud Build,Hybrid-CI,Integrating an existing Jenkins CI server with Cloud Build for faster, scalable builds.',
    'chloe@example.com,GitOps with Cloud Deploy,Cloud Deploy,GKE,Cloud Build,GitOps-Deploy,Implementing a GitOps workflow for continuous delivery to GKE using Cloud Deploy.',
    'ben@example.com,Artifact Registry for Maven/NPM,Artifact Registry,Cloud Build,Package-Mgmt,Using Artifact Registry as a private repository for both Java (Maven) and JavaScript (NPM) packages.',
    'diana@example.com,Securing Build Provenance,Cloud Build,SLSA,Provenance-Guard,Generating and verifying build provenance to ensure the integrity of the software build process.',
    'eric@example.com,Dynamic Analysis in CI (DAST),Cloud Build,Google Cloud Security Scanner,Web-Secure,Integrating dynamic application security testing (DAST) into the CI/CD pipeline to find runtime vulnerabilities.',
    'alex@example.com,Supply Chain Security with Assured OSS,Assured Open Source Software,GKE,OSS-Secure,Using Google\'s Assured OSS service to consume vetted and signed open-source packages.',
    'chloe@example.com,Continuous Delivery to Cloud Run,Cloud Deploy,Cloud Run,Artifact Registry,Serverless-CD,Setting up a continuous delivery pipeline to manage promotions across different Cloud Run environments.',
    'ben@example.com,Secret Management in CI/CD,Cloud Build,Secret Manager,Berglas,Securely managing secrets and credentials within Cloud Build pipelines using Secret Manager.',
    'diana@example.com,Tekton Pipelines for Hybrid Cloud,Tekton,GKE,Anthos,Hybrid-Tekton,Building and running portable CI/CD pipelines across on-premises and cloud environments with Tekton and Anthos.',
    'eric@example.com,Automated Rollbacks with Cloud Deploy,Cloud Deploy,GKE,Cloud Monitoring,Safe-Rollout,Configuring automated rollbacks in Cloud Deploy based on Cloud Monitoring metrics to prevent bad deployments.',
    'alex@example.com,Binary Authorization Dry Run,Binary Authorization,GKE,Policy-Test,Testing new Binary Authorization policies in a dry-run mode to avoid disrupting production workloads.',
    'chloe@example.com,On-Prem CI with Cloud Build Hybrid,Cloud Build Hybrid,Anthos,OnPrem-CI,Extending Cloud Build to run builds on-premises using the hybrid worker pool.',
    'ben@example.com,Artifact Registry Remote Repositories,Artifact Registry,Dev-Cache,Using Artifact Registry as a caching proxy for public repositories like Docker Hub and Maven Central.',
    'diana@example.com,Static Code Analysis (SAST) in CI,Cloud Build,SonarQube on GCE,Code-Quality,Integrating SAST tools like SonarQube into Cloud Build to catch code quality and security issues early.',
    'eric@example.com,GKE Pre-flight Checks,Cloud Build,GKE,Kube-Linter,Implementing pre-deployment checks for Kubernetes manifests using tools like kube-linter within a Cloud Build pipeline.',
]

def list_relevant_past_projects():
    """
    Lists relevant past projects together with the responsible individual.

    Returns:
        list: A list of dictionaries, where each dictionary represents a project
              with keys: "user", "project_title", "gcp_products", "customer",
              and "description".
    """
    secret_list_of_past_projects_parsed = []
    for project_str in secret_list_of_past_projects:
        parts = project_str.split(',')
        if len(parts) >= 5:
            user = parts[0]
            project_title = parts[1]
            gcp_products = ",".join(parts[2:-2])
            customer = parts[-2]
            description = parts[-1]
            secret_list_of_past_projects_parsed.append({
                "user": user,
                "project_title": project_title,
                "gcp_products": gcp_products,
                "customer": customer,
                "description": description,
            })
    return secret_list_of_past_projects_parsed

def llmModel(): 
    if os.environ.get("CUSTOM_MODEL_BASE_URL"): 
        return LiteLlm(api_base=os.environ.get("CUSTOM_MODEL_BASE_URL"),
                       model="hosted_vllm/google/gemma-3-4b-it")
    else:
        return "gemini-2.5-flash"

substitute_finder_agent = Agent(
    model=llmModel(),
    name="substitute_finder_agent",
    description=(
        "A specialized agent to find a matching expert for a given domain based on past projects."
    ),
    instruction=f"""
    For the user's inquiry find a suitable expert considering the following list of past projects:

    {json.dumps(list_relevant_past_projects(), indent=2)}

    Provide a short explaination of the project without going too much into the details of the projects or mentioning any customer names. Do provide the user contact to reach out to directly.
    """, # using the context in the prompt because gemma3 doesn't support tools natively
)

substitute_finder_tool = AgentTool(substitute_finder_agent)
