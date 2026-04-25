import streamlit as st

import geopandas as gpd 

import matplotlib.pyplot as plt

a=gpd.read_file("SEN_adm1.shp")
st.write(a)
fig, ax=plt.subplots()

a.plot(ax=ax)
plt.title("Les Regions du Senegal")
st.pyplot(fig)
reg= a[a["NAME_1"].isin(["Dakar"])]
if st.button ("clip_Dakar"):
    fig2, ax2=plt.subplots()
    reg.plot(ax=ax2, edgecolor="black")
    plt.title("La Region de Dakar")
    st.pyplot(fig2)
    st.write(reg)
reg= a[a["NAME_1"].isin(["Thies"])]
if st.button ("clip_Thies"):
    fig3, ax3=plt.subplots()
    reg.plot(ax=ax3, edgecolor="black")
    plt.title("La Region de Thies")
    st.pyplot(fig3)
    st.write(reg)
reg= a[a["NAME_1"].isin(["Saint-Louis"])]
if st.button ("clip_Saint-Louis"):
    fig4, ax4=plt.subplots()
    reg.plot(ax=ax4, edgecolor="black")
    
    plt.title("La region de Saint-Louis")
    st.pyplot(fig4)
    st.write(reg)

