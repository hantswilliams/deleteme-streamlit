import streamlit as st
import pandas as pd
import numpy as np


# title
st.title("Congressional Vote on Charlie Kirk")

## create a container for filters with two columns
filter_col1, filter_col2 = st.container().columns(2)

with filter_col1:
    ## create select box for party filter
    party_filter = st.selectbox("Select Party to Filter", options=["All", "Republican", "Democrat"])

with filter_col2:
    ## create text input for name search
    name_search = st.text_input("Search by Name")

## create a container that has two columns and two rows
col1, col2 = st.columns(2)
with col1:
    st.header("Vote Analysis")
    ## dataframe preview
    df = pd.read_csv('congress_votes_119-2025_h282.csv')
    if party_filter != "All":
        df = df[df['party'] == party_filter]
    if name_search:
        df = df[df['name'].str.contains(name_search, case=False)]
    st.dataframe(df)

    ## create pie chart by party
    party_counts = df['party'].value_counts()
    st.subheader("Vote Distribution by Party")
    st.bar_chart(party_counts) 

with col2:
    st.header("Details")

    ## create a stacked bar chart by state and party, with vote counts
    state_party_counts = df.groupby(['state', 'party'])['vote'].count().unstack().fillna(0)
    st.subheader("Vote Counts by State and Party")
    st.bar_chart(state_party_counts)

    ## create a table with name and their vote and their party
    st.subheader("Detailed Vote Records")
    detailed_votes = df[['name', 'vote', 'party']]
    st.table(detailed_votes)







