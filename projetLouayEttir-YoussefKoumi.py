#!/usr/bin/env python
# coding: utf-8

# In[21]:


import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
#Loading + Partie Nettoyage des données 
df=pd.read_csv("retail_sales.csv")
df.head() #Affichage de dataframe (5 lignes afin de déterminer le bon démarche de nettoyage des données)
#df.dtypes #Observation Des Types de données a modifier
#df.shape #verification du nombre de lignes et de colonnes


# In[22]:


df.isnull().sum() #avant remplissage des valeurs manquantes


# In[23]:


df["Date"]=pd.to_datetime(df["Date"])
#df.dtypes Verification De la conversion de la colonne Date en format datetime


# In[24]:


df=df.drop_duplicates() #Suppression des doublons
df = df[~df['Category'].isin(['Null', 'NaN?','Nan'])] #Suppression des lignes avec des valeurs non valides dans la colonne Category
df = df[~df['Region'].isin(['Nan'])] #Suppression des lignes avec des valeurs non valides dans la colonne Region
df = df[(df["Quantity"] > 0) & (df["Sales"] > 0)] #Suppression des lignes avec des valeurs négatives ou nulles dans les colonnes Quantity et Sales


# In[25]:


df.duplicated().sum() #Verification des valeurs doublons


# In[26]:


#Pour cette partie,on a rempli tous les valeurs manquants par la moyenne ou bien la valeur la plus fréquente
df["Category"]=df["Category"].fillna(df["Category"].mode()[0])
df["Sales"]=df["Sales"].fillna(df["Sales"].mean()) 
df["Quantity"]=df["Quantity"].fillna(df["Quantity"].mean())
df["Region"]=df["Region"].fillna(df["Region"].mode()[0])
df.isnull().sum() #Verification des valeurs manquantes 


# In[27]:


#Ajout de nouvelles colonnes, simification de l'analyse de la date et le jour de la semaine
df["Year"]=df["Date"].dt.year
df["Month"]=df["Date"].dt.month
df["Day"]=df["Date"].dt.day
df["Day_name"]=df["Date"].dt.day_name()
#df #verification de l'ajout des nouvelles colonnes year,month,day,day_name


# In[28]:


#df.dtypes #derniere verification des types de données de toutes les colonnes de df


# In[29]:


#Analyse Données KPIs

#Analyse Des Colonnes
df['Sales'].sum() #somme des ventes
df['Profit'].sum() #somme des profits
df['Sales'].mean() #moyenne des ventes
df['Profit'].mean() #moyenne des profits
df['Quantity'].sum() #somme des quantités vendues


# In[30]:


#affichage des sommes de ventes par catégorie
df.groupby('Category')['Sales'].sum().sort_values(ascending=False)


# In[31]:


#affichage des sommes de ventes par région
df.groupby('Region')['Sales'].sum()


# In[32]:


#affichage des sommes de ventes par mois
df['month'] = df['Date'].dt.month
df.groupby('month')['Sales'].sum()


# In[33]:


df.groupby('Category')['Sales'].agg(['mean','min','max']) #moyenne,min et max des ventes par catégorie


# In[34]:


df.groupby('Region')['Sales'].agg(['mean','min','max']) #moyenne,min et max des ventes par région


# In[35]:


#analyse graphique

#Ventes par catégories
category_sales = df.groupby('Category')['Sales'].sum()
plt.figure(figsize=(8, 5))
category_sales.plot(kind='pie', autopct='%1.1f%%')
plt.title('Total des Ventes par Catégorie')
plt.show()

#Ventes par région
region_sales = df.groupby('Region')['Sales'].sum()
plt.figure(figsize=(8, 5))
region_sales.plot(kind='bar')
plt.title('Total des Ventes par Région')
plt.xlabel('Région')
plt.ylabel('Total des Ventes')
plt.show()

#Ventes par mois
month_sales = df.groupby('month')['Sales'].sum()
plt.figure(figsize=(8, 5))
month_sales.plot(kind='line')
plt.title('Total des Ventes par Mois')
plt.xlabel('Mois')
plt.ylabel('Total des Ventes')
plt.show()


# In[36]:


st.title("Dashboard de Ventes (Retailing) au Détail")
st.write(df)


# In[ ]:


#get_ipython().system("python -m jupyter nbconvert --to script projetLouayEttir-YoussefKoumi.ipynb output=ProjetLouayEttir-YoussefKoumi.py #conversion d'un fichier jupyter en fichier python normal (execution dans le terminal)")

