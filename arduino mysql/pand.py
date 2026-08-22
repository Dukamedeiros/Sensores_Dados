import pandas as pd
from sklearn.metrics import silhouette_score
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from sklearn.cluster import KMeans
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay, classification_report


# Carregar o CSV
df = pd.read_csv(r"C:\Users\User\OneDrive\Desktop\arduino mysql\leituras.csv")

# Ver primeiras linhas
print(df.head())

# Informações gerais
print(df.info())

# Estatísticas descritivas
print(df.describe())

# Converter coluna de datahora para datetime
df['datahora'] = pd.to_datetime(df['datahora'])

# Gráfico de temperatura ao longo do tempo
plt.figure(figsize=(10,5))
plt.plot(df['datahora'], df['temperatura'], label="Temperatura")
plt.xlabel("Tempo")
plt.ylabel("Temperatura (°C)")
plt.title("Temperatura ao longo do tempo")
plt.legend()
plt.show()

# Distribuição da umidade
sns.histplot(df['umidade'], bins=20, kde=True)
plt.title("Distribuição da Umidade")
plt.show()

# Correlação entre variáveis
sns.heatmap(df[['temperatura','umidade','som']].corr(), annot=True, cmap="coolwarm")
plt.title("Matriz de Correlação")
plt.show()

# Features e target
X = df[['umidade','som']]
y = df['temperatura']

# Divisão treino/teste
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Modelo
model = LinearRegression()
model.fit(X_train, y_train)

# Previsões
y_pred = model.predict(X_test)

print("MSE:", mean_squared_error(y_test, y_pred))
print("R²:", r2_score(y_test, y_pred))

# Criar coluna categórica
df['som_class'] = (df['som'] > 500).astype(int)  # 1 = alto, 0 = baixo

X = df[['temperatura','umidade']]
y = df['som_class']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

y_pred = clf.predict(X_test)

print(classification_report(y_test, y_pred))

X = df[['temperatura','umidade','som']]

kmeans = KMeans(n_clusters=3, random_state=42)
df['cluster'] = kmeans.fit_predict(X)

sns.scatterplot(x='temperatura', y='umidade', hue='cluster', data=df, palette='Set1')
plt.title("Clusters de leituras")
plt.show()


plt.figure(figsize=(12,6))
plt.plot(df['datahora'], df['som'], color='purple', linewidth=1)
plt.title("Ondas Sonoras ao longo do tempo")
plt.xlabel("Data/Hora")
plt.ylabel("Intensidade do Som")
plt.show()

# Maior pico de som
pico_som = df.loc[df['som'].idxmax()]
print("Maior pico de som:", pico_som['datahora'], pico_som['som'])

# Menor pico de som
vale_som = df.loc[df['som'].idxmin()]
print("Menor pico de som:", vale_som['datahora'], vale_som['som'])

# Maior pico de umidade
pico_umid = df.loc[df['umidade'].idxmax()]
print("Maior pico de umidade:", pico_umid['datahora'], pico_umid['umidade'])

# Menor pico de umidade
vale_umid = df.loc[df['umidade'].idxmin()]
print("Menor pico de umidade:", vale_umid['datahora'], vale_umid['umidade'])

# Criar labels: 1 se for pico de som ou umidade, 0 caso contrário
df['pico'] = ((df['som'] >= df['som'].quantile(0.95)) | 
              (df['umidade'] >= df['umidade'].quantile(0.95))).astype(int)

X = df[['temperatura','umidade','som']]
y = df['pico']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

y_pred = clf.predict(X_test)
print(classification_report(y_test, y_pred))


# Média de temperatura e umidade
medias = [df['temperatura'].mean(), df['umidade'].mean()]
labels = ['Temperatura Média', 'Umidade Média']

plt.figure(figsize=(6,6))
plt.pie(medias, labels=labels, autopct='%1.1f%%', colors=['orange','blue'])
plt.title("Proporção Temperatura vs Umidade")
plt.show()

# Previsões já feitas: y_pred
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("MSE:", mse)
print("R²:", r2)

# Gráfico comparando valores reais vs previstos
plt.figure(figsize=(8,6))
plt.scatter(y_test, y_pred, color='blue', alpha=0.6)
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--')
plt.xlabel("Valores reais")
plt.ylabel("Valores previstos")
plt.title("Regressão Linear - Temperatura")
plt.show()

# Previsões já feitas: y_pred
print(classification_report(y_test, y_pred))

# Matriz de confusão
cm = confusion_matrix(y_test, y_pred)
disp = ConfusionMatrixDisplay(confusion_matrix=cm)
disp.plot(cmap="Blues")
plt.title("Matriz de Confusão - Classificação Som")
plt.show()

X = df[['temperatura','umidade','som']]
score = silhouette_score(X, df['cluster'])
print("Silhouette Score:", score)

# Visualização dos clusters
plt.figure(figsize=(8,6))
plt.scatter(df['temperatura'], df['umidade'], c=df['cluster'], cmap='Set1', alpha=0.6)
plt.xlabel("Temperatura")
plt.ylabel("Umidade")
plt.title("Clusters KMeans - Silhouette Score: {:.2f}".format(score))
plt.show()


