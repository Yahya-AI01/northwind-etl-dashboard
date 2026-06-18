import dash
from dash import dcc, html, dash_table
import plotly.express as px
import pandas as pd
import plotly.graph_objects as go
from plotly import graph_objects as go

# Charger les fichiers corrigés
df_orders = pd.read_csv(r"C:\Users\gucd4\Desktop\NORTHWIND_PROJCT\csv_files_project\fact_orders.csv", delimiter=";", encoding="ISO-8859-1")
df_customers = pd.read_csv(r"C:\Users\gucd4\Desktop\NORTHWIND_PROJCT\csv_files_project\dim_customers.csv", delimiter=";", encoding="ISO-8859-1")
df_categories = pd.read_csv(r"C:\Users\gucd4\Desktop\NORTHWIND_PROJCT\csv_files_project\dim_categories.csv", delimiter=";", encoding="ISO-8859-1")
df_employees = pd.read_csv(r"C:\Users\gucd4\Desktop\NORTHWIND_PROJCT\csv_files_project\dim_employees.csv", delimiter=";", encoding="ISO-8859-1")
df_suppliers = pd.read_csv(r"C:\Users\gucd4\Desktop\NORTHWIND_PROJCT\csv_files_project\dim_suppliers.csv", delimiter=";", encoding="ISO-8859-1")
df_shippers = pd.read_csv(r"C:\Users\gucd4\Desktop\NORTHWIND_PROJCT\csv_files_project\dim_shippers.csv", delimiter=";", encoding="ISO-8859-1")
df_region = pd.read_csv(r"C:\Users\gucd4\Desktop\NORTHWIND_PROJCT\csv_files_project\dim_region.csv", delimiter=";", encoding="ISO-8859-1")
df_employee_territories = pd.read_csv(r"C:\Users\gucd4\Desktop\NORTHWIND_PROJCT\csv_files_project\dim_employee_territories.csv", delimiter=";", encoding="ISO-8859-1")
df_products = pd.read_csv(r"C:\Users\gucd4\Desktop\NORTHWIND_PROJCT\csv_files_project\dim_product.csv", delimiter=";", encoding="ISO-8859-1")
df_us_states = pd.read_csv(r"C:\Users\gucd4\Desktop\NORTHWIND_PROJCT\csv_files_project\dim_us_states.csv", delimiter=";", encoding="ISO-8859-1")

# Calculer les indicateurs clés
total_ventes = df_orders["unit_price"].sum()
nombre_commandes = df_orders["order_id"].nunique()

# Créer un graphique en nuage de points 3D
graph_ventes_3d = px.scatter_3d(df_orders, x="product_id", y="quantity", z="unit_price", color="unit_price",
                                 title="Répartition des Ventes en 3D", labels={"x": "Produit", "y": "Quantité Vendue", "z": "Prix Unitaire"})

# Compter le nombre de commandes par pays
orders_per_country = df_orders.groupby("ship_country")["order_id"].count().reset_index()

# Créer un graphique en barres
graph_barres = px.bar(
    orders_per_country,
    x="ship_country",
    y="order_id",
    title="Nombre de Commandes par Pays",
    labels={"ship_country": "Pays", "order_id": "Nombre de Commandes"},
    color="order_id",
    color_continuous_scale=px.colors.sequential.Blues 
)

# Créer un graphique linéaire
graph_line = px.line(df_orders, x="order_date", y="unit_price", title="Evolution des Prix Unitaires dans le Temps",
                     labels={"x": "Date de Commande", "y": "Prix Unitaire"})

# Créer un graphique radar
# Calculer les moyennes des ventes par produit
avg_sales_by_product = df_orders.groupby("product_id")["unit_price"].mean().reset_index()

# Graphiques pour la page 3
import plotly.express as px
import pandas as pd

# Fusion des données pour obtenir les employés par territoire
territory_data = pd.merge(df_orders, df_employee_territories, on="employee_id", how="left")

# Comptage des employés par territoire
territory_count = territory_data.groupby("territory_id")["employee_id"].nunique().reset_index()
territory_count.rename(columns={"employee_id": "Nombre d'Employés"}, inplace=True)

# Création du graphique en Scatter Plot
graph_territory = px.scatter(
    territory_count,
    x="territory_id",
    y="Nombre d'Employés",
    size="Nombre d'Employés",  
    color="territory_id",  
    title="Répartition des Employés par Territoire",
    labels={"territory_id": "Territoire", "Nombre d'Employés": "Nombre d'Employés"},
    color_continuous_scale=px.colors.sequential.Blues, 
)


# 2️⃣ Répartition des employés par région (Bar Chart)
region_data = pd.merge(territory_data, df_region, on="region_id")
graph_region = px.bar(
    region_data,
    x="region_description",
    y="employee_id",
    title="Répartition des Employés par Région",
    labels={"region_description": "Région", "employee_id": "Nombre d'Employés"},
    color="employee_id",
    barmode="group",
    color_discrete_sequence=px.colors.qualitative.Dark24
)

# Graphique : Ventes totales par employé (Bar Chart Horizontal - Ordre décroissant)
employee_sales = df_orders.groupby("employee_id")["unit_price"].sum().reset_index()

graph_top_employees = px.bar(
    employee_sales.sort_values(by="unit_price", ascending=False), 
    x="unit_price",
    y="employee_id",
    title="Ventes Totales par Employé",
    labels={"employee_id": "Employé", "unit_price": "Ventes Totales (€)"},
    orientation="h",
    color_discrete_sequence=["#FFA500"], 
)



# 4️⃣ Répartition des commandes par employé (Pie Chart)
employee_orders = df_orders.groupby("employee_id").size().reset_index(name='order_count')
graph_employee_orders = px.pie(
    employee_orders,
    names="employee_id",
    values="order_count",
    title="Répartition des Commandes par Employé",
    color_discrete_sequence=px.colors.qualitative.Pastel 
)

# 5️⃣ Graphique de densité des ventes par employé (Box Plot)
graph_sales_density = px.box(
    df_orders,
    x="employee_id",
    y="unit_price",
    title="Distribution des Ventes par Employé",
    color="employee_id",
    color_discrete_sequence=px.colors.qualitative.Set2
)

# Regroupement des commandes par employé et par date
employee_order_trend = df_orders.groupby(["order_date", "employee_id"]).size().reset_index(name="order_count")

# Création du graphique en Aires
graph_employee_orders_trend = px.area(
    employee_order_trend,
    x="order_date",
    y="order_count",
    color="employee_id",
    title="Évolution des Commandes par Employé",
    labels={"order_date": "Date de Commande", "order_count": "Nombre de Commandes", "employee_id": "Employé"},
    color_discrete_sequence=px.colors.qualitative.Set2,  
)


# 7️⃣ Graphique à bulles (Bubble Chart) : Ventes par employé
graph_bubble_employees = px.scatter(
    employee_sales,
    x="employee_id",
    y="unit_price",
    size="unit_price",
    color="employee_id",
    title="Nombre de Ventes par Employé",
    color_discrete_sequence=px.colors.qualitative.Bold
)

# 8️⃣ Histogramme groupé pour les performances des employés par région
region_employee_performance = region_data.groupby(["region_description", "employee_id"])["unit_price"].sum().reset_index()
graph_region_employee = px.bar(
    region_employee_performance,
    x="region_description",
    y="unit_price",
    color="employee_id",
    title="Performances des Employés par Région",
    barmode="group",
    color_discrete_sequence=px.colors.qualitative.Dark24
)

# Graphiques pour la page 4
# 1. Répartition des clients par pays

graph_customer_country = px.bar(df_customers, x="country", title="Répartition des Clients par Pays", labels={"x": "Pays", "y": "Nombre de Clients"})


# 4. Répartition des expéditions par transporteur

shipper_orders = pd.merge(df_orders, df_shippers, on="shipper_id")
graph_shipper_performance = px.pie(shipper_orders, names="shipper_name", title="Répartition des Expéditions par Transporteur")

# Créer un graphique radar avec Plotly
radar_chart = go.Figure(
    go.Scatterpolar(
        r=avg_sales_by_product["unit_price"],
        theta=avg_sales_by_product["product_id"],
        fill='toself',
        line=dict(color='cyan'),
        name="Prix Moyen par Produit"
    )
)

radar_chart.update_layout(
    polar=dict(
        radialaxis=dict(
            visible=True,
            range=[0, avg_sales_by_product["unit_price"].max()]
        )
    ),
    title="Graphique Radar des Ventes Moyennes par Produit"
)

graph_bubble = px.scatter(df_orders, x="product_id", y="quantity", size="unit_price", color="unit_price",
                          hover_name="product_id", title="Analyse des Ventes par Produit",
                          labels={"product_id": "Produit", "quantity": "Quantité", "unit_price": "Prix Unitaire"})

graph_sunburst = px.sunburst(df_orders.merge(df_products, on="product_id").merge(df_categories, on="category_id"),
                             path=["category_name", "product_name"], values="quantity",
                             title="Répartition des Ventes par Catégorie et Produit",
                             color="quantity", color_continuous_scale="Blues")

heatmap_data = df_orders.pivot_table(index="employee_id", columns="product_id", values="quantity", aggfunc="sum").fillna(0)
graph_heatmap = px.imshow(heatmap_data, labels=dict(x="Produit", y="Employé", color="Quantité vendue"),
                          title="Performance des Employés par Produit", color_continuous_scale="Purples")

graph_map = px.choropleth(df_customers, locations="country", locationmode="country names",
                          title="Répartition Géographique des Clients", color="customer_id",
                          color_continuous_scale="Viridis")

graph_treemap = px.treemap(shipper_orders, path=["shipper_name"], values="order_id",
                            title="Répartition des Expéditions par Transporteur",
                            color="order_id", color_continuous_scale="Plasma")

df_orders["order_date"] = pd.to_datetime(df_orders["order_date"], format="%d-%m-%Y", errors='coerce')
df_orders["shipped_date"] = pd.to_datetime(df_orders["shipped_date"])
graph_gantt = px.timeline(df_orders, x_start="order_date", x_end="shipped_date", y="shipper_id",
                          title="Délais de Livraison par Transporteur", color="shipper_id")

# 1️⃣ Répartition des Produits par Catégorie (Pie Chart)
graph_product_category = px.pie(
    df_products, 
    names="category_id", 
    title="Répartition des Produits par Catégorie",
    hole=0.4,  
    color_discrete_sequence=px.colors.sequential.Plasma
)

# 2️⃣ Top 10 Produits les Plus Vendus (Horizontal Bar Chart)
graph_top_products = px.bar(
    df_orders.groupby("product_id")["quantity"].sum().nlargest(10).reset_index(),
    x="quantity", 
    y="product_id", 
    title="Top 10 Produits les Plus Vendus",
    orientation="h",
    color="quantity",
    color_continuous_scale=px.colors.sequential.Magma
)

# 3️⃣ Évolution du Chiffre d'Affaires des Produits (Area Chart)
df_orders["revenue"] = df_orders["unit_price"] * df_orders["quantity"]
graph_product_sales_trend = px.area(
    df_orders.groupby("order_date")["revenue"].sum().reset_index(),
    x="order_date", 
    y="revenue", 
    title="Évolution du Chiffre d'Affaires des Produits",
    color_discrete_sequence=["#1f77b4"]
)

# 4️⃣ Chiffre d'Affaires par Client (Bar Chart)
revenue_per_client = df_orders.groupby("customer_id")["revenue"].sum().reset_index()
graph_price_distribution = px.bar(
    revenue_per_client.nlargest(10, "revenue"),
    x="customer_id", 
    y="revenue", 
    title="Chiffre d'Affaires par Client",
    color="revenue",
    color_continuous_scale=px.colors.sequential.Bluered
)

# 5️⃣ Nombre de Commandes Passées par Client (Bar Chart)
orders_per_client = df_orders.groupby("customer_id")["order_id"].count().reset_index()
graph_radar_products = px.bar(
    orders_per_client.nlargest(10, "order_id"),
    x="customer_id", 
    y="order_id", 
    title="Nombre de Commandes Passées par Client",
    color="order_id",
    color_continuous_scale=px.colors.sequential.Viridis
)

# 6️⃣ Corrélation Prix vs Quantité Vendue (Heatmap)
graph_price_quantity_correlation = px.density_heatmap(
    df_orders, 
    x="unit_price", 
    y="quantity", 
    title="Corrélation Prix vs Quantité Vendue",
    color_continuous_scale="Turbo"
)




#fact_orders["order_date"] = pd.to_datetime(fact_orders["order_date"])
new_clients = df_orders.groupby("order_date")["customer_id"].nunique().cumsum().reset_index()
new_clients.columns = ["Date", "Clients Cumulés"]

graph_nouveaux_clients = px.line(
    new_clients,
    x="Date",
    y="Clients Cumulés",
    title="Évolution des Nouveaux Clients",
    markers=True,
    line_shape="spline",
    color_discrete_sequence=["#32CD32"]
)

client_orders = df_orders["customer_id"].value_counts().reset_index()
client_orders.columns = ["Client", "Nombre de Commandes"]

graph_frequence_achat = px.histogram(
    client_orders,
    x="Nombre de Commandes",
    nbins=20,
    title="Répartition de la Fréquence d'Achat des Clients",
    color_discrete_sequence=["#FFA07A"]
)



# 3️⃣ Nouveau Diagramme de Sankey des flux de commandes
sankey_data = dict(
    source=[0, 1, 2, 2, 3],
    target=[1, 2, 3, 4, 4],
    value=[120, 180, 140, 220, 260]
)
sankey_fig = go.Figure(go.Sankey(
    node=dict(label=["Clients", "Commandes", "Produits", "Entrepôt", "Livraisons"]),
    link=sankey_data
))
sankey_fig.update_layout(title_text="Flux Optimisé des Commandes (Sankey)")
# 4
order_region_bar = px.bar(df_orders, 
                          x="total_amout", 
                          y="ship_country", 
                          title="Ventes Totales par Pays", 
                          orientation='h', 
                          color="total_amout",
                          labels={"total_amout": "Montant Total", "ship_country": "Pays"},
                          height=600)

# 5️⃣ Graphique de Pareto des produits les plus vendus
product_sales = df_orders.groupby("product_id")["quantity"].sum().reset_index()
product_sales = product_sales.sort_values("quantity", ascending=False)
product_sales["cumulative_sales"] = product_sales["quantity"].cumsum()
pareto_chart = px.bar(product_sales, x="product_id", y="quantity", title="Graphique de Pareto des Produits")

# 6️⃣ Analyse des délais de livraison avec un Violin Plot
df_orders["shipped_date"] = pd.to_datetime(df_orders["shipped_date"], errors='coerce')
df_orders["delivery_time"] = (df_orders["shipped_date"] - df_orders["order_date"]).dt.days
violin_plot = px.violin(df_orders, y="delivery_time", title="Analyse des Délais de Livraison")


# PAGE 7 :

# 1️⃣ Répartition des Expéditions par Transporteur (Bar Chart au lieu d’un Pie Chart)
graph_shipper_distribution = px.bar(
    df_orders.groupby("shipper_id")["order_id"].count().reset_index(),
    x="shipper_id",
    y="order_id",
    title="Nombre Total d'Expéditions par Transporteur",
    color="order_id",
    color_continuous_scale="Blues"
)

# 2️⃣ Délai Moyen de Livraison par Transporteur (Box Plot pour une meilleure analyse des délais)
df_orders["delivery_time"] = (df_orders["shipped_date"] - df_orders["order_date"]).dt.days
graph_delivery_time = px.box(
    df_orders,
    x="shipper_id",
    y="delivery_time",
    title="Analyse des Délais de Livraison par Transporteur",
    color="shipper_id"
)

# 3️⃣ Carte des Expéditions (Choropleth avec le volume d’expéditions)

df_orders["shipment_count"] = df_orders.groupby("shipper_id")["order_id"].transform("count")

graph_delivery_map = px.scatter_geo(
    df_orders.drop_duplicates(subset=["shipper_id"]),
    locations="ship_country",
    locationmode="country names",
    size="shipment_count",
    title="Répartition des Expéditions par Pays",
    projection="natural earth",
    color="shipment_count",
    color_continuous_scale="Reds"
)

# 4️⃣ Flux des Commandes dans le Temps (Courbe de tendance au lieu d'un histogramme)
graph_shipping_delay_analysis = px.density_heatmap(
    df_orders,
    x="order_date",
    y="shipper_id",
    z="delivery_time",  
    color_continuous_scale="Reds",
    title="Carte Thermique des Retards de Livraison",
    labels={"delivery_time": "Temps de Livraison (jours)", "shipper_id": "Transporteur"}
)


# 5️⃣ Analyse des Retards de Livraison (Scatter Plot avec tendance)

graph_delivery_delay = px.histogram(
    df_orders,
    x="delivery_time",
    color="shipper_id",
    title="Distribution des Délais de Livraison par Transporteur",
    labels={"delivery_time": "Délai de Livraison (jours)", "shipper_id": "Transporteur"},
    barmode="overlay",  
    opacity=0.75
)



# 6
graph_shipments = px.line(
    df_orders,
    x="order_date",
    y="delivery_time", 
    color="shipper_id",
    title="Tendance des Expéditions par Transporteur",
    labels={"delivery_time": "Durée (jours)", "shipper_id": "Transporteur"},
    markers=True,
    line_dash="shipper_id",
    height=600
)






# Initialiser l'application Dash
app = dash.Dash(__name__)


# Fonction pour générer la barre de navigation
def nav_bar(position='top-right'): 
    if position == 'top-right':
        return html.Div([ 
            dcc.Link(html.Button("Page D'accueil", id="btn-page1", style=button_style), href='/'),
            dcc.Link(html.Button("Ventes", id="btn-page2", style=button_style), href='/page-2'),
            dcc.Link(html.Button("Employé - Territoires", id="btn-page3", style=button_style), href='/page-3'),
            dcc.Link(html.Button("Expédition", id="btn-page4", style=button_style), href='/page-4'),
            dcc.Link(html.Button("Produits", id="btn-page5", style=button_style), href='/page-5'),
            dcc.Link(html.Button("Clients", id="btn-page6", style=button_style), href='/page-6'),
            dcc.Link(html.Button("Logistique", id="btn-page7", style=button_style), href='/page-7'),
        ], style={
            'position': 'absolute',
            'top': '40px',
            'right': '20px',
            'display': 'flex',
            'justifyContent': 'flex-end'
        })
    
    elif position == 'bottom-center': 
        return html.Div([  
            dcc.Link(html.Button("Page D'accueil", id="btn-page1", style=button_style), href='/'),
            dcc.Link(html.Button("Ventes", id="btn-page2", style=button_style), href='/page-2'),
            dcc.Link(html.Button("Employé - Territoires", id="btn-page3", style=button_style), href='/page-3'),
            dcc.Link(html.Button("Expédition", id="btn-page4", style=button_style), href='/page-4'),
            dcc.Link(html.Button("Produits", id="btn-page5", style=button_style), href='/page-5'),
            dcc.Link(html.Button("Clients", id="btn-page6", style=button_style), href='/page-6'),
            dcc.Link(html.Button("Logistique", id="btn-page7", style=button_style), href='/page-7'),
        ], style={
            'position': 'absolute',
        'top': '570px',
        'right': '505px',
        'display': 'flex',
        'justifyContent': 'flex-end'
        })

# Style des boutons pour éviter la répétition
button_style = {
    'background-color': '#6C5CE7',
    'border': 'none',
    'color': 'white',
    'padding': '10px 20px',
    'text-align': 'center',
    'font-size': '16px',
    'margin': '10px 5px',
    'cursor': 'pointer',
    'border-radius': '5px',
    'transition': 'all 0.3s ease'
}


# Layout de la page 1 (Page d'Accueil sans graphiques)
page_1 = html.Div([ 
    nav_bar(position='bottom-center'),  
    html.Div([ 
        html.H1("DASHBOARD D'UNE BASE DE DONNÉES DÉCISIONNELLE", style={
            'color': 'white',
            'padding': '50px',
            'textAlign': 'center',
            'backgroundColor': 'transparent',  
            'border': '5px solid #6C5CE7',  
            'borderRadius': '20px',
            'width': '50%',
            'margin': '0 auto',  
            'boxShadow': '0 4px 8px rgba(0, 0, 0, 0.3)',
            'fontSize': '32px',
        })
    ], style={
        'display': 'flex',
        'justifyContent': 'center',
        'alignItems': 'center',
        'height': '100vh',  
        'backgroundColor': '#1E1B3C'  
    }),
])

page_2 = html.Div(style={'backgroundColor': '#1E1B3C', 'color': 'white', 'padding': '20px'}, children=[
    nav_bar(position='top-right'), 

    # Titre
    html.Div([ 
        html.H1("Analyse des Ventes", style={
            'color': 'white',
            'padding': '10px',
            'border': '2px solid white',
            'borderRadius': '10px',
            'textAlign': 'center',
            'width': 'max-content',
            'marginLeft': '10px',
            'backgroundColor': 'transparent',
        })
    ], style={'marginBottom': '20px'}),

    # Statistiques globales
    html.Div([
        html.P(f"Total des ventes: {total_ventes:.2f} €"),
        
        html.P(f"Nombre total de commandes: {nombre_commandes}"),
    ], style={'textAlign': 'center'}),

    # Graphiques principaux en grille
    html.Div([
        html.Div([
            dcc.Graph(figure=graph_ventes_3d),
        ], style={'width': '48%', 'padding': '10px'}),

        html.Div([
            dcc.Graph(figure=radar_chart), 
        ], style={'width': '48%', 'padding': '10px'})
    ], style={'display': 'flex', 'justifyContent': 'space-between'}),

    # Autres graphiques en colonne
    html.Div([
        dcc.Graph(id="bubble_chart", figure=graph_bubble),
        dcc.Graph(id="sunburst_chart", figure=graph_sunburst),
        dcc.Graph(id="heatmap_chart", figure=graph_heatmap),
    ], style={'padding': '10px'}),

    dcc.Graph(figure=graph_barres),
    dcc.Graph(figure=graph_line),
])


# Layout de la page 3 : Analyse des Employés et Territoires
page_3 = html.Div(style={'backgroundColor': '#1E1B3C', 'color': 'white', 'padding': '20px'}, children=[
    nav_bar(position='top-right'),  

    # Titre avec un cadre blanc
    html.Div([ 
        html.H1("Analyse des Employés et Territoires", style={
            'color': 'white',
            'padding': '10px',
            'border': '2px solid white',
            'borderRadius': '10px',
            'textAlign': 'center',
            'width': 'max-content',
            'marginLeft': '10px',
            'backgroundColor': 'transparent',
        })
    ], style={'marginBottom': '20px'}),

    # Graphiques en ligne (territoires & régions)
    html.Div([
        html.Div([dcc.Graph(figure=graph_territory)], style={'width': '48%', 'padding': '10px'}),
        html.Div([dcc.Graph(figure=graph_region)], style={'width': '48%', 'padding': '10px'}),
    ], style={'display': 'flex', 'justifyContent': 'space-between'}),

    # Graphiques en colonne
    html.Div([
        dcc.Graph(figure=graph_top_employees),
        dcc.Graph(figure=graph_employee_orders),
    ], style={'display': 'grid', 'gridTemplateColumns': '1fr', 'gap': '20px'}),

    # Nouveaux graphiques
    html.Div([
        html.Div([dcc.Graph(figure=graph_sales_density)], style={'width': '48%', 'padding': '10px'}),
        html.Div([dcc.Graph(figure=graph_employee_orders_trend)], style={'width': '48%', 'padding': '10px'}),
    ], style={'display': 'flex', 'justifyContent': 'space-between'}),

    html.Div([
        html.Div([dcc.Graph(figure=graph_bubble_employees)], style={'width': '48%', 'padding': '10px'}),
        html.Div([dcc.Graph(figure=graph_region_employee)], style={'width': '48%', 'padding': '10px'}),
    ], style={'display': 'flex', 'justifyContent': 'space-between'}),
])

# Layout de la page 4 : Analyse des Clients et Expéditions
page_4 = html.Div(style={'backgroundColor': '#1E1B3C', 'color': 'white', 'padding': '20px'}, children=[
    nav_bar(position='top-right'),

    # Titre avec un cadre blanc
    html.Div([ 
        html.H1("Analyse des Clients et Expéditions", style={
            'color': 'white',
            'padding': '10px',
            'border': '2px solid white',
            'borderRadius': '10px',
            'textAlign': 'center',
            'width': 'max-content',
            'marginLeft': '10px',
            'backgroundColor': 'transparent',
        })
    ], style={'marginBottom': '20px'}),

    html.Div([
        html.Div([dcc.Graph(figure=graph_customer_country)], style={'width': '48%', 'padding': '10px'}),
        html.Div([dcc.Graph(figure=graph_shipper_performance)], style={'width': '48%', 'padding': '10px'}),
    ], style={'display': 'flex', 'justifyContent': 'space-between'}),

    dcc.Graph(figure=graph_map),
    dcc.Graph(figure=graph_treemap),
    dcc.Graph(figure=graph_gantt),
])

# Ajout des layouts pour les pages 5, 6 et 7

page_5 = html.Div(style={'backgroundColor': '#1E1B3C', 'color': 'white', 'padding': '20px'}, children=[
    nav_bar(position='top-right'),

    # Titre avec un cadre blanc
    html.Div([ 
        html.H1("Analyse des Produits", style={
            'color': 'white',
            'padding': '10px',
            'border': '2px solid white',
            'borderRadius': '10px',
            'textAlign': 'center',
            'width': 'max-content',
            'marginLeft': '10px',
            'backgroundColor': 'transparent',
        })
    ], style={'marginBottom': '20px'}),

    # Grilles des graphiques
    html.Div([
        html.Div([dcc.Graph(figure=graph_product_category)], style={'width': '48%', 'padding': '10px'}),
        html.Div([dcc.Graph(figure=graph_top_products)], style={'width': '48%', 'padding': '10px'}),
    ], style={'display': 'flex', 'justifyContent': 'space-between'}),

    html.Div([
        html.Div([dcc.Graph(figure=graph_product_sales_trend)], style={'width': '48%', 'padding': '10px'}),
        html.Div([dcc.Graph(figure=graph_price_distribution)], style={'width': '48%', 'padding': '10px'}),
    ], style={'display': 'flex', 'justifyContent': 'space-between'}),

    html.Div([
        html.Div([dcc.Graph(figure=graph_radar_products)], style={'width': '48%', 'padding': '10px'}),
        html.Div([dcc.Graph(figure=graph_price_quantity_correlation)], style={'width': '48%', 'padding': '10px'}),
    ], style={'display': 'flex', 'justifyContent': 'space-between'}),
])


page_6 = html.Div(style={'backgroundColor': '#1E1B3C', 'color': 'white', 'padding': '20px'}, children=[
    nav_bar(position='top-right'),

    # Titre avec un cadre blanc
    html.Div([ 
        html.H1("Analyse des Clients", style={
            'color': 'white',
            'padding': '10px',
            'border': '2px solid white',
            'borderRadius': '10px',
            'textAlign': 'center',
            'width': 'max-content',
            'marginLeft': '10px',
            'backgroundColor': 'transparent',
        })
    ], style={'marginBottom': '20px'}),

    html.Div([
        html.Div([dcc.Graph(figure=graph_frequence_achat)], style={'width': '48%', 'padding': '10px'}),
        html.Div([dcc.Graph(figure=graph_nouveaux_clients)], style={'width': '48%', 'padding': '10px'}),
    ], style={'display': 'flex', 'justifyContent': 'space-between'}),

    html.Div([
        html.Div([dcc.Graph(figure=sankey_fig)], style={'width': '48%', 'padding': '10px'}),
        html.Div([dcc.Graph(figure=graph_delivery_map)], style={'width': '48%', 'padding': '10px'}),
    ], style={'display': 'flex', 'justifyContent': 'space-between'}),

    html.Div([
        html.Div([dcc.Graph(figure=pareto_chart)], style={'width': '48%', 'padding': '10px'}),
        html.Div([dcc.Graph(figure=violin_plot)], style={'width': '48%', 'padding': '10px'}),
    ], style={'display': 'flex', 'justifyContent': 'space-between'}),
])

page_7 = html.Div(style={'backgroundColor': '#1E1B3C', 'color': 'white', 'padding': '20px'}, children=[
    nav_bar(position='top-right'),

    # Titre avec un cadre blanc
    html.Div([ 
        html.H1("Analyse Logistique", style={
            'color': 'white',
            'padding': '10px',
            'border': '2px solid white',
            'borderRadius': '10px',
            'textAlign': 'center',
            'width': 'max-content',
            'marginLeft': '10px',
            'backgroundColor': 'transparent',
        })
    ], style={'marginBottom': '20px'}),


    html.Div([
        html.Div([dcc.Graph(figure=graph_shipper_distribution)], style={'width': '48%', 'padding': '10px'}),
        html.Div([dcc.Graph(figure=graph_delivery_time)], style={'width': '48%', 'padding': '10px'}),
    ], style={'display': 'flex', 'justifyContent': 'space-between'}),

    html.Div([
        html.Div([dcc.Graph(figure=order_region_bar)], style={'width': '48%', 'padding': '10px'}),
        html.Div([dcc.Graph(figure=graph_shipments)], style={'width': '48%', 'padding': '10px'}),
    ], style={'display': 'flex', 'justifyContent': 'space-between'}),

    html.Div([
        html.Div([dcc.Graph(figure=graph_shipping_delay_analysis)], style={'width': '48%', 'padding': '10px'}),
        html.Div([dcc.Graph(figure=graph_delivery_delay)], style={'width': '48%', 'padding': '10px'}),
    ], style={'display': 'flex', 'justifyContent': 'space-between'}),
])

# ✅ Définir le layout principal AVANT de déclarer le callback
app.layout = html.Div([
    dcc.Location(id='url', refresh=False),  
    html.Div(id='page-content')  
])

# Modifier le callback pour inclure les nouvelles pages
@app.callback(
    dash.dependencies.Output('page-content', 'children'),
    [dash.dependencies.Input('url', 'pathname')]
)
def display_page(pathname):
    if pathname == '/page-2':
        return page_2
    elif pathname == '/page-3':
        return page_3
    elif pathname == '/page-4':
        return page_4
    elif pathname == '/page-5':
        return page_5
    elif pathname == '/page-6':
        return page_6
    elif pathname == '/page-7':
        return page_7
    else:
        return page_1

if __name__ == "__main__":
    app.run_server(debug=True)