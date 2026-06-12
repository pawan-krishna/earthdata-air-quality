import streamlit as st
import pickle
import networkx as nx

# This is the code you already have to load the graph
with open('knowledge_graph.pkl', 'rb') as f:
    G = pickle.load(f)

st.title("Space Biology Knowledge Engine 🚀")
st.write(f"Knowledge graph loaded with {G.number_of_nodes()} nodes and {G.number_of_edges()} edges.")
st.write("---") # Add a horizontal line to separate sections

# This is the new code to create a search bar
st.header("Search the Knowledge Graph")
keyword = st.text_input("Enter a keyword (e.g., mice, microgravity, ISS):")
search_button = st.button("Search")

# When the search button is clicked, run the query
if search_button:
    if keyword in G.nodes:
        # Find all neighbors of the keyword
        related_entities = list(G.neighbors(keyword))
        st.write(f"Entities related to '{keyword}':")
        for entity in related_entities:
            st.write(f"- {entity}")
    else:
        st.write(f"Keyword '{keyword}' not found in the graph. Try another one.")