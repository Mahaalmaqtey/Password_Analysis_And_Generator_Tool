
🔐 Password Analysis & Generator Tool

A powerful desktop application built with Python that helps users analyze, generate, and visualize the strength of passwords. The app uses Tkinter for GUI, SQLite for local data storage, and integrates data analysis and clustering to give insights about password security.

🚀 Features
	•	Password Strength Analysis: Checks for length, uppercase, lowercase, digits, and special characters.
	•	Password Generation: Generates strong passwords based on user-provided keywords.
	•	Statistics & Visualization: Displays password strength distribution and clustering analysis using matplotlib and KMeans.
	•	Database Storage: Keeps a record of all analyzed and generated passwords in a local SQLite database.

📂 Project Structure
	•	main.py → Main application file with GUI, password logic, and statistics.
	•	passwords.db → SQLite database storing password records.

🛠 Requirements
	•	Python 3.8+
	•	Libraries:

pip install matplotlib numpy scikit-learn

⚡ How to Run

python main.py

🎯 Use Cases
	•	Educational tool to learn about password security and strength metrics.
	•	Practical demonstration of GUI programming with Tkinter.
	•	Data analysis and clustering for password datasets.
