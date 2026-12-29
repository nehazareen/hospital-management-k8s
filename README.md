# Hospital Management — Two-Tier Kubernetes Demo

A simple read-only patient directory using HTML, Nginx and Python's standard library. No database or Python dependencies are needed.

Browser → frontend (Nginx:80) → backend-service (ClusterIP:5000) → backend pods (Python:5000).

## Local computer

Extract this project into `~/k8s-app/hospital-management`. Open that folder in VS Code. The supplied manifests are templates; you can instead create them on EC2 as described in your Word guide.

Create two public Docker Hub repositories: `k8s-backend` and `k8s-frontend`.

Replace YOUR_DOCKERHUB_USERNAME with your own lowercase Docker Hub username in all image commands and both Deployment YAML files.

```bash
cd ~/k8s-app/hospital-management
docker login
docker build -t YOUR_DOCKERHUB_USERNAME/k8s-backend:v1 ./backend
docker build -t YOUR_DOCKERHUB_USERNAME/k8s-frontend:v1 ./frontend
docker push YOUR_DOCKERHUB_USERNAME/k8s-backend:v1
docker push YOUR_DOCKERHUB_USERNAME/k8s-frontend:v1
```

If your EC2 nodes have a different CPU architecture from your laptop, build both images with the target platform: add `--platform linux/amd64` for x86-64 or `--platform linux/arm64` for ARM64.

Create an empty repository named `hospital-management` on GitHub (without a README, license or .gitignore). Replace YOUR_GITHUB_USERNAME with your GitHub username.

```bash
git init
git add .
git commit -m "Add hospital management application"
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/hospital-management.git
git push -u origin main
```

## EC2 (existing Kind cluster)

```bash
mkdir -p ~/k8s-app
cd ~/k8s-app
git clone https://github.com/YOUR_GITHUB_USERNAME/hospital-management.git
cd hospital-management/manifests
```

Make sure the image references in both deployment files match the Docker Hub images you pushed. If following the Word guide's exercise, create the four files here using the supplied manifest examples.

```bash
kubectl create namespace k8s-app
kubectl -n k8s-app apply -f backend-service.yaml
kubectl -n k8s-app apply -f backend-deployment.yaml
kubectl -n k8s-app rollout status deployment/backend --timeout=180s
kubectl -n k8s-app apply -f frontend-service.yaml
kubectl -n k8s-app apply -f frontend-deployment.yaml
kubectl -n k8s-app rollout status deployment/frontend --timeout=180s
kubectl -n k8s-app get pods,svc
kubectl -n k8s-app port-forward svc/frontend-service 8080:80
```

If the namespace already exists, skip the create namespace command.

Leave that EC2 terminal running. The frontend is a NodePort service (30080), but Kind nodes are containers, so this lab uses port forwarding rather than exposing the NodePort directly on the EC2 host.

From a second local terminal, create an SSH tunnel. Use your own key file path, EC2 address and SSH user (`ubuntu` for Ubuntu, typically `ec2-user` for Amazon Linux).

```bash
ssh -i ~/Downloads/my-key.pem -N -L 8080:127.0.0.1:8080 ubuntu@EC2_PUBLIC_IP
```

Open http://localhost:8080 in your laptop browser. The page displays three sample patients and the backend pod hostname. Click Refresh patients to fetch from the API again.

This is a classroom demo with fictional data, not a production hospital system.
