# 🚀 Draftly: AI-Powered Engineering Idea Generator

Draftly is a sophisticated, full-stack project discovery platform. It uses **Machine Learning** to bridge the gap between a student's current skill set and their next big engineering innovation, providing tailored project roadmaps through a high-performance microservices architecture.

### 🔗 [Live Demo: Explore Draftly](https://devilrai830.github.io/draftly/)

---

## 🏗️ System Architecture & Tech Stack

This project demonstrates a professional **Polyglot Microservices** approach, leveraging multiple languages and frameworks for their specific strengths:

* **Frontend:** A responsive, dark-themed UI built with **HTML5/CSS3** (Glassmorphism) and **JavaScript (Fetch API)**.
* **Primary Backend (Java / Spring Boot):** Acts as the core service engine, managing RESTful API communication and business logic.
* **Intelligence Layer (Python / Flask + ML):** A specialized microservice utilizing **Machine Learning** to analyze user skills and complexity levels to generate optimized project recommendations.
* **Database (MongoDB Atlas):** A cloud-hosted NoSQL database for flexible, scalable storage of user entries and generated project data.



---

## 🔥 Key Technical Highlights

### **1. AI-Driven Recommendations**
The Flask-based intelligence layer processes user inputs (skills, domain, complexity) through a logic engine to provide relevant, achievable project ideas rather than random suggestions.

### **2. Cross-Language API Integration**
Demonstrates seamless communication between **Java (Spring Boot)** and **Python (Flask)**. The frontend interacts with these services asynchronously to ensure a smooth, "single-page" user experience without reloads.

### **3. Enterprise Data Management**
By integrating **MongoDB Atlas**, the application utilizes a schema-less design, allowing for rapid iteration and the storage of complex, nested project data structures.

---

## 🛠️ Technology Summary
* **Languages:** Java, Python, JavaScript
* **Frameworks:** Spring Boot, Flask
* **Database:** MongoDB Atlas (Cloud NoSQL)
* **AI/ML:** Logic-based recommendation engine
* **Deployment:** GitHub Pages (Frontend), Render (Backends)

---

## ⚙️ How to Run Locally
1.  **Clone the Repo:** ```bash
    git clone [https://github.com/DEVILRAI830/draftly.git](https://github.com/DEVILRAI830/draftly.git)
    ```
2.  **Environment Setup:** Configure your `application.properties` with your MongoDB Atlas URI.
3.  **Run Services:** * Start the Spring Boot application (Port 8080).
    * Start the Flask server (Port 5000).
4.  **Launch:** Open `index.html` in your browser (use VS Code "Live Server" for best results).

---
*Developed with ❤️ by Vansh*