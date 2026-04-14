<h1>RAG Document QA</h1>

<p>A basic document-based Question Answering system built using Python and LangChain.</p>

<h2>Description</h2>
<p>This project demonstrates a simple Retrieval-Augmented Generation (RAG) concept by:</p>
<ul>
  <li>Converting text into embeddings</li>
  <li>Storing them in a vector database (FAISS)</li>
  <li>Retrieving relevant information based on user queries</li>
</ul>

<h2>Technologies Used</h2>
<ul>
  <li>Python</li>
  <li>LangChain</li>
  <li>FAISS</li>
  <li>Sentence Transformers</li>
</ul>

<h2>How to Run</h2>
<ol>
  <li>Install dependencies:<br>
      <code>pip install langchain faiss-cpu sentence-transformers</code>
  </li>
  <li>Add your text data in <b>data.txt</b></li>
  <li>Run the script:<br>
      <code>python app.py</code>
  </li>
</ol>

<h2>Example</h2>
<p>Ask a question like:</p>
<code>What is Artificial Intelligence?</code>

<p>The system retrieves the most relevant answer from the document.</p>

<h2>Key Concept</h2>
<p>This project demonstrates the basic idea of RAG (Retrieval-Augmented Generation) using similarity search.</p>
