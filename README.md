<h1 align="center">📊 Customer Sentiment Analysis Dashboard</h1>

<h3 align="center">CodeAlpha Data Analytics Internship | Task 4 – Sentiment Analysis</h3>

<p align="center">
<b>Transforming Customer Feedback into Meaningful Business Insights Using Python and NLP</b>
</p>

<p align="center">
<img src="https://img.shields.io/badge/Python-3.x-blue?logo=python">
<img src="https://img.shields.io/badge/Streamlit-Dashboard-red?logo=streamlit">
<img src="https://img.shields.io/badge/Pandas-Data%20Analysis-purple?logo=pandas">
<img src="https://img.shields.io/badge/Matplotlib-Visualization-orange">
<img src="https://img.shields.io/badge/NLP-Sentiment%20Analysis-green">
</p>

<h1>📌 1. Project Overview</h1>

<p align="justify">
The <b>Customer Sentiment Analysis Dashboard</b> is an interactive and user-friendly application developed using <b>Python, Streamlit, Pandas, and Natural Language Processing (NLP)</b>. It analyzes customer reviews, identifies opinions and emotions, and transforms unstructured feedback into <b>meaningful business insights</b>.
</p>

<p align="justify">
The application automatically classifies customer feedback into three sentiment categories:
</p>

<p>
🟢 <b>Positive Sentiment:</b> Represents customer satisfaction, happiness, and favorable experiences.<br>
🟡 <b>Neutral Sentiment:</b> Represents balanced, objective, or informational customer opinions.<br>
🔴 <b>Negative Sentiment:</b> Highlights customer dissatisfaction, complaints, and unfavorable experiences.
</p>

<p align="justify">
In addition to sentiment classification, the dashboard detects five major emotions:
<b>😊 Joy | 😠 Anger | 😢 Sadness | 😨 Fear | 🤝 Trust</b>.
</p>

<p align="justify">
Through <b>interactive charts, product-wise comparisons, and review filtering</b>, the project helps understand customer satisfaction and identify opportunities for product and service improvement.
</p>

<h1>🎯 2. Project Objectives</h1>

<p align="justify">
The primary objective of this project is to convert customer feedback into <b>actionable insights</b> through sentiment analysis, emotion detection, and data visualization.
</p>

🔍 Customer Feedback Analysis: Analyze customer reviews and understand opinions.

💬 Sentiment Classification: Identify Positive, Negative, and Neutral sentiments.

😊 Emotion Detection: Discover emotions expressed in customer feedback.

📊 Product Comparison: Compare customer sentiment across different products.

📈 Data Visualization: Present sentiment and emotion patterns through graphs.

💡 Business Insights: Identify customer satisfaction and areas requiring improvement.

📥 Result Export: Download analyzed customer reviews in CSV format.

<h1>✨ 3. Key Features</h1>

<p align="justify">
The dashboard provides essential features for analyzing customer opinions and presenting results through an interactive interface.
</p>

💬 Sentiment Classification: Automatically categorizes reviews into Positive, Negative, and Neutral sentiments.

😊 Emotion Detection: Identifies Joy, Anger, Sadness, Fear, and Trust.

🖥️ Interactive Dashboard: Provides an easy-to-use interface developed using Streamlit.

📊 Sentiment Distribution: Visualizes the overall distribution of customer opinions.

📦 Product-Wise Analysis: Compares sentiment patterns across different products.

🎭 Emotion Visualization: Displays the frequency of different customer emotions.

🔎 Review Search and Filtering: Allows users to search and filter individual customer reviews.

💡 Business Insights: Highlights customer feedback patterns and potential improvement areas.

📥 CSV Export: Allows users to download analyzed results for further analysis.


<h2>🛠️ 4. Technologies Used</h2>

<p align="justify">
The project uses Python and its data analytics libraries for customer sentiment analysis, data processing, and interactive visualization.
</p>

<table>
  <thead>
    <tr>
      <th align="center">Sr. No.</th>
      <th>Technology</th>
      <th>Purpose</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center">01</td>
      <td>🐍 <b>Python</b></td>
      <td>Core programming and application development.</td>
    </tr>
    <tr>
      <td align="center">02</td>
      <td>🖥️ <b>Streamlit</b></td>
      <td>Interactive dashboard development.</td>
    </tr>
    <tr>
      <td align="center">03</td>
      <td>🐼 <b>Pandas</b></td>
      <td>Data cleaning, manipulation, and analysis.</td>
    </tr>
    <tr>
      <td align="center">04</td>
      <td>📊 <b>Matplotlib</b></td>
      <td>Graphs, charts, and data visualization.</td>
    </tr>
    <tr>
      <td align="center">05</td>
      <td>🧠 <b>NLP Techniques</b></td>
      <td>Sentiment classification and emotion detection.</td>
    </tr>
    <tr>
      <td align="center">06</td>
      <td>📁 <b>CSV</b></td>
      <td>Customer review dataset storage and result export.</td>
    </tr>
  </tbody>
</table>

<h2>📂 5. Project Structure</h2>

<pre>
CodeAlpha_SentimentAnalysis/
│
├── app.py
│
├── requirements.txt
│
├── README.md
│
└── dataset/
  └── customer_reviews.csv
</pre>

<h1>📊 6. Dashboard Visualizations</h1>

<p align="justify">
The <b>Customer Sentiment Analysis Dashboard</b> transforms customer reviews into meaningful visual insights through interactive charts and graphical representations. It helps businesses understand customer satisfaction, evaluate product performance, and discover emotional patterns.
</p>

📈 6.1 Overall Sentiment Distribution

<p align="justify">
Provides a visual breakdown of customer reviews into <b>Positive, Neutral, and Negative</b> categories, offering a clear picture of overall customer satisfaction.
</p>

📦 6.2 Product-Wise Sentiment Analysis

<p align="justify">
Highlights customer opinions across different products, helping identify <b>best-performing products, customer preferences, and areas for improvement.</b>
</p>

😊 6.3 Customer Emotion Distribution

<p align="justify">
Identifies and visualizes five major customer emotions: <b>Joy, Anger, Sadness, Fear, and Trust</b>, providing deeper insights into customer experiences.
</p>

📉 6.4 Sentiment Percentage Comparison

<p align="justify">
Presents a percentage-based comparison of all three sentiment categories to highlight <b>positive feedback, neutral opinions, and negative experiences.</b>
</p>

🔎 6.5 Customer Review Analysis

<p align="justify">
Offers an interactive review exploration feature with <b>search and filtering options</b>, allowing users to examine individual customer feedback and its corresponding sentiment classification.
</p>

<p align="center">
<b>📊 Turning Customer Feedback into Actionable Business Insights!</b>
</p>

<h2>🔍 7. Analysis Workflow</h2>

<table>
<thead>
<tr>
<th>Step</th>
<th>Process</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>01</td>
<td><b>Data Loading</b></td>
<td>Import customer review data using Pandas.</td>
</tr>
<tr>
<td>02</td>
<td><b>Text Processing</b></td>
<td>Clean and preprocess review text.</td>
</tr>
<tr>
<td>03</td>
<td><b>Sentiment Analysis</b></td>
<td>Apply predefined positive and negative word dictionaries.</td>
</tr>
<tr>
<td>04</td>
<td><b>Emotion Detection</b></td>
<td>Identify customer emotions using predefined vocabulary.</td>
</tr>
<tr>
<td>05</td>
<td><b>Sentiment Classification</b></td>
<td>Assign Positive, Neutral, and Negative labels.</td>
</tr>
<tr>
<td>06</td>
<td><b>Data Analysis</b></td>
<td>Analyze sentiment distribution and product-wise feedback.</td>
</tr>
<tr>
<td>07</td>
<td><b>Data Visualization</b></td>
<td>Present analytical findings using Matplotlib.</td>
</tr>
<tr>
<td>08</td>
<td><b>Result Export</b></td>
<td>Download analyzed customer reviews in CSV format.</td>
</tr>
</tbody>
</table>

<h2>🧠 8. Methodology</h2>

<p align="justify">
The project uses a <b>Lexicon-Based Sentiment Analysis Approach</b> to classify customer reviews based on predefined vocabulary and rule-based techniques.
</p>

🛠️ 4. Technologies Used

<table>
<thead>
<tr>
<th>Sr. No.</th>
<th>Technology</th>
<th>Purpose</th>
</tr>
</thead>
<tbody>
<tr>
<td>01</td>
<td><b>Python</b></td>
<td>Core programming language</td>
</tr>
<tr>
<td>02</td>
<td><b>Streamlit</b></td>
<td>Interactive dashboard development</td>
</tr>
<tr>
<td>03</td>
<td><b>Pandas</b></td>
<td>Data cleaning, manipulation, and analysis</td>
</tr>
<tr>
<td>04</td>
<td><b>Matplotlib</b></td>
<td>Data visualization and graphical representation</td>
</tr>
<tr>
<td>05</td>
<td><b>NLP Techniques</b></td>
<td>Sentiment and emotion analysis</td>
</tr>
<tr>
<td>06</td>
<td><b>CSV</b></td>
<td>Dataset storage and analysis export</td>
</tr>
</tbody>
</table>

<p align="justify">
<b>Note:</b> This is a rule-based NLP implementation, not a machine learning model trained on labeled data. Its predictions depend on predefined vocabulary and implemented rules. Complex expressions such as sarcasm may not always be classified accurately.
</p>

<h2>⚙️ 9. Installation and Setup</h2>

Step 1: Clone the Repository

<pre>
git clone https://github.com/snehaldighe2005/CodeAlpha_SentimentAnalysis.git
</pre>

Step 2: Navigate to the Project Folder

<pre>
cd CodeAlpha_SentimentAnalysis
</pre>

Step 3: Create a Virtual Environment

<pre>
python -m venv venv
</pre>

Step 4: Activate the Virtual Environment

Windows PowerShell:

<pre>
.\venv\Scripts\Activate.ps1
</pre>

Windows Command Prompt:

<pre>
venv\Scripts\activate
</pre>

macOS / Linux:

<pre>
source venv/bin/activate
</pre>

Step 5: Install Dependencies

<pre>
python -m pip install -r requirements.txt
</pre>

Step 6: Run the Streamlit Application

<pre>
python -m streamlit run app.py
</pre>

<p>
<b>Local Dashboard URL:</b> http://localhost:8501
</p>

<h2>📈 10. Business Applications</h2>

Customer satisfaction analysis.
Product feedback analysis.
Business intelligence.
Marketing strategy improvement.
Customer experience monitoring.
Product improvement.

<h2>🚀 11. Future Enhancements</h2>

Machine learning-based sentiment classification.
Advanced NLP models such as BERT.
Multilingual customer review analysis.
Real-time customer feedback analysis.
Improved contextual emotion detection.
Advanced visualizations using Plotly.
Automated business insight generation.

<h2>🏁 12. Conclusion</h2>

<p align="justify">
The <b>Customer Sentiment Analysis Dashboard</b> demonstrates how Python-based data analysis and NLP techniques can transform customer reviews into meaningful business insights. It provides sentiment classification, emotion detection, product-wise comparison, and interactive visualizations to understand customer feedback and support data-driven business decisions.
</p>

<p>
<b>Developed as part of the CodeAlpha Data Analytics Internship – Task 4: Sentiment Analysis.</b>
</p>

🏢 13. Internship Information

<table>
  <thead>
    <tr>
      <th>Detail</th>
      <th>Information</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>Organization</b></td>
      <td>CodeAlpha</td>
    </tr>
    <tr>
      <td><b>Internship Domain</b></td>
      <td>Data Analytics</td>
    </tr>
    <tr>
      <td><b>Project Name</b></td>
      <td>Customer Sentiment Analysis Dashboard</td>
    </tr>
    <tr>
      <td><b>Task Number</b></td>
      <td>Task 4</td>
    </tr>
    <tr>
      <td><b>Task Title</b></td>
      <td>Sentiment Analysis</td>
    </tr>
    <tr>
      <td><b>Technologies</b></td>
      <td>Python, Streamlit, Pandas, Matplotlib, NLP</td>
    </tr>
    <tr>
      <td><b>Website</b></td>
      <td><a href="https://www.codealpha.tech/">CodeAlpha</a></td>
    </tr>
  </tbody>
</table>


<h2>👩‍💻 14. Author</h2>

<p>
  👩‍💻 <b>Snehal Dighe</b><br>
  🎓 BCS Graduate | Currently Pursuing MCS<br>
  📊 Aspiring Data Analyst
</p>

<p>
  🔗 <b>GitHub:</b>
  <a href="https://github.com/snehaldighe2005">
    Visit My GitHub Profile
  </a>
</p>

 

<p align="center">
⭐ <b>Thank You for Visiting My Project!</b> ⭐
</p>

<p align="center">
If you find this project useful, consider giving this repository a star!
</p>

<p align="center">
<b>Developed with Python | CodeAlpha Data Analytics Internship</b>
</p>
