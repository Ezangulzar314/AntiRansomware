# 🛡️ AI-Based Anti-Ransomware Detection System

## 📌 Project Overview

The AI-Based Anti-Ransomware Detection System is a machine learning project that detects suspicious file system activities that resemble ransomware attacks. The system continuously monitors a selected folder, records file operations, trains an AI model using collected activity data, and predicts whether the current activity is normal or malicious.

This project demonstrates how Artificial Intelligence can be combined with real-time file monitoring to identify ransomware-like behavior before significant damage occurs.

---

# ✨ Features

- 📁 Real-time folder monitoring
- 📊 Automatic activity logging to CSV
- 🤖 Machine Learning based ransomware detection
- 🔍 Detection of:
  - File Creation
  - File Modification
  - File Deletion
  - File Renaming
- ⚠️ Real-time ransomware alerts
- 🧪 Safe ransomware simulator for testing
- 💾 Automatic model saving
- 📈 Dataset generation for AI training

---

# 🏗 Project Structure

```
AntiRansomware/
│
├── app.py
├── README.md
├── requirements.txt
│
├── monitor/
│   └── monitor.py
│
├── detector/
│   └── detector.py
│
├── simulator/
│   └── simulator.py
│
├── models/
│   ├── train_model.py
│   └── ransomware_model.pkl
│
├── dataset/
│   └── activity_log.csv
│
├── docs/
│
├── screenshots/
│
└── TestFolder/
```

---

# 🛠 Technologies Used

- Python 3.13
- Watchdog
- Pandas
- NumPy
- Scikit-learn
- Joblib
- CSV

---

# ⚙ Installation

Clone the repository

```bash
git clone https://github.com/Ezangulzar314/AntiRansomware.git
```

Go inside the project

```bash
cd AntiRansomware
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 📦 Required Libraries

```
watchdog
pandas
numpy
scikit-learn
joblib
```

or install manually

```bash
pip install watchdog pandas numpy scikit-learn joblib
```

---

# 🚀 How to Run

## Step 1 – Start Folder Monitoring

```bash
python monitor/monitor.py
```

Select the folder to monitor.

Example:

```
C:\Users\Admin\Downloads\AntiRansomware\TestFolder
```

---

## Step 2 – Generate Activity

Run the ransomware simulator.

```bash
python simulator/simulator.py
```

This safely generates ransomware-like file activities inside the TestFolder.

---

## Step 3 – Train the AI Model

```bash
python models/train_model.py
```

The trained model is automatically saved as

```
models/ransomware_model.pkl
```

---

## Step 4 – Start AI Detection

```bash
python detector/detector.py
```

The detector continuously monitors the latest activity and predicts whether the behavior is:

```
✅ Normal Activity
```

or

```
🚨 RANSOMWARE DETECTED
```

---

# 🧠 Machine Learning Model

Model Used:

- Random Forest Classifier

Input Features:

- Created Files
- Modified Files
- Deleted Files
- Renamed Files

Output:

- 0 → Normal Activity
- 1 → Ransomware Activity

---

# 📊 Dataset

The monitoring system automatically creates

```
dataset/activity_log.csv
```

Example

| Time | Created | Modified | Deleted | Renamed | Label |
|------|----------|-----------|-----------|-----------|---------|
|08:37:22|1|1|0|0|0|
|08:45:33|31|104|32|32|1|

---

# 🔄 Workflow

```
Folder Monitoring
        │
        ▼
Collect File Events
        │
        ▼
Store Activity in CSV
        │
        ▼
Train Machine Learning Model
        │
        ▼
Load Trained Model
        │
        ▼
Predict Live Activity
        │
        ▼
Display Alert
```

---

# 📷 Screenshots

Add screenshots here.

Example:

- Folder Monitoring
- Activity Log
- AI Model Training
- Detection Result
- Ransomware Simulator

---

# 🎯 Applications

- Enterprise Security
- Endpoint Protection
- Educational Research
- Cybersecurity Projects
- AI-based Threat Detection

---

# 🔮 Future Improvements

- Deep Learning based detection
- Desktop GUI
- Email notifications
- Automatic file backup
- File quarantine
- Live dashboard
- Cloud monitoring
- Threat reports
- Real-time graphs

---

# 📚 Learning Outcomes

Through this project, the following concepts were implemented:

- Machine Learning
- Cybersecurity
- File System Monitoring
- Python Programming
- Dataset Generation
- AI Model Training
- Real-Time Prediction

---

# 👨‍💻 Author

**Ezan Gulzar**

B.Tech Computer Science Engineering (AI & ML)

Ashoka Institute of Technology & Management

Varanasi, India

---

# 📄 License

This project is developed for educational and internship purposes.

---

# ⭐ Acknowledgements

Thanks to the open-source Python community and the developers of:

- Scikit-learn
- Watchdog
- Pandas
- NumPy
- Joblib

for providing excellent tools that made this project possible.