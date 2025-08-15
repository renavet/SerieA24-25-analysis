import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

path="/home/renato/Desktop/analisi serie A/SerieA24-25-analysis/players_table.csv"
df =pd.read_csv(path)

selezione=['player_name','goals','xG','xA','assists']
dfs=df[selezione]


df_filtered = df[(df['xG'] >= 5) & (df['goals'] >= 5)]
xg = df_filtered['xG']
G = df_filtered['goals']
xa = df_filtered['xA']
player = df_filtered['player_name']
assists=df_filtered['assists']

def xG_G():
    plt.figure(figsize=(30,26))
    plt.scatter(xg, G, c=G, cmap='magma')  # Use corrected G and xg
    plt.xlabel("xG")  # Added x-axis label
    plt.ylabel("Goals")  # Added y-axis label
    plt.title("Goals vs Expected Goals")  # Added a title
    plt.colorbar(label="Goals") #Add a colorbar to understand the coloring
    for i in range(len(player)):
        plt.annotate(player.iloc[i], (xg.iloc[i], G.iloc[i]), fontsize=8, ha='center', va='top')
    plt.savefig("Xg-G.pdf")
    #plt.show() #Display the graph

xG_G()

def xG_xA():
	plt.figure(figsize=(30,26))
	plt.scatter(xg,xa,cmap='magma')
	plt.xlabel("xG")
	plt.ylabel("xA")
	plt.title("xG-xA")
	plt.colorbar(label="xG")
	for i in range(len(player)):
		plt.annotate(player.iloc[i],(xg.iloc[i],xa.iloc[i]),fontsize=8,ha='center',va='top')
		
	plt.savefig("xG-xA.pdf")
	#plt.show()
	
	
xG_xA()

def assist_xA():
	plt.figure(figsize=(30,26))
	plt.scatter(assists,xa,cmap='magma')
	plt.xlabel("assists")
	plt.ylabel("xA")
	plt.title("assists-xA")
	plt.colorbar(label="assists")
	for i in range(len(player)):
		plt.annotate(player.iloc[i],(assists.iloc[i],xa.iloc[i]),fontsize=8,ha='center',va='top')
		
	plt.savefig("assists-xA.pdf")
	#plt.show()
	
	
assist_xA()


def xG_G_assist():
	
    fig = plt.figure(figsize=(30,26))
    ax = fig.add_subplot(111, projection='3d')

    scatter = ax.scatter(xg, G, assists, c=G, cmap='magma')

    ax.set_xlabel('xg')
    ax.set_ylabel('goals')
    ax.set_zlabel('assists')
    ax.set_title('xG-Goals-Assist (3D)')


    ax.set_xlim(min(xg)-1, max(xg)+1)
    ax.set_ylim(min(G)-1, max(G)+1)
    ax.set_zlim(min(assists)-1, max(assists)+1)

    
    for i in range(len(player)):
        ax.text(xg.iloc[i], G.iloc[i], assists.iloc[i], 
                player.iloc[i], fontsize=8, ha='center', va='bottom')


    plt.colorbar(scatter)
    plt.savefig('3d.pdf')


xG_G_assist()