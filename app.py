# ====================================================================
# SISTEMA DE LÓGICA DIFUSA - SISTEMA DE PROPINAS EN RESTAURANTE
# ====================================================================
# Instrucciones: Copia este código completo en Google Colab

# INSTALACIÓN DE LIBRERÍA (solo se ejecuta la primera vez)
print("Instalando scikit-fuzzy...")
!pip install scikit-fuzzy -q
print("✓ Instalación completada\n")

import numpy as np
import matplotlib.pyplot as plt
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# Configurar estilo de gráficos
plt.style.use('seaborn-v0_8-darkgrid')
plt.rcParams['figure.figsize'] = (14, 10)

print("="*60)
print("  SISTEMA DE LÓGICA DIFUSA - PROPINAS EN RESTAURANTE")
print("="*60)

# ====================================================================
# 1. DEFINIR VARIABLES DE ENTRADA Y SALIDA
# ====================================================================

# Variables de entrada
calidad_servicio = ctrl.Antecedent(np.arange(0, 11, 0.1), 'calidad_servicio')
calidad_comida = ctrl.Antecedent(np.arange(0, 11, 0.1), 'calidad_comida')

# Variable de salida
propina = ctrl.Consequent(np.arange(0, 26, 0.1), 'propina')

print("\n✓ Variables definidas:")
print(f"  - Calidad del Servicio: 0-10")
print(f"  - Calidad de la Comida: 0-10")
print(f"  - Propina (salida): 0-25%")

# ====================================================================
# 2. DEFINIR FUNCIONES DE PERTENENCIA
# ====================================================================

# Funciones de pertenencia para Calidad del Servicio
calidad_servicio['pobre'] = fuzz.trimf(calidad_servicio.universe, [0, 0, 5])
calidad_servicio['promedio'] = fuzz.trimf(calidad_servicio.universe, [0, 5, 10])
calidad_servicio['bueno'] = fuzz.trimf(calidad_servicio.universe, [5, 10, 10])

# Funciones de pertenencia para Calidad de la Comida
calidad_comida['mala'] = fuzz.trapmf(calidad_comida.universe, [0, 0, 1, 3])
calidad_comida['decente'] = fuzz.trimf(calidad_comida.universe, [1, 5, 9])
calidad_comida['excelente'] = fuzz.trapmf(calidad_comida.universe, [7, 9, 10, 10])

# Funciones de pertenencia para Propina (salida)
propina['baja'] = fuzz.trimf(propina.universe, [0, 0, 13])
propina['media'] = fuzz.trimf(propina.universe, [0, 13, 25])
propina['alta'] = fuzz.trimf(propina.universe, [13, 25, 25])

print("\n✓ Funciones de pertenencia definidas")

# ====================================================================
# 3. VISUALIZAR FUNCIONES DE PERTENENCIA
# ====================================================================

fig, axes = plt.subplots(nrows=3, ncols=1, figsize=(12, 10))

# Gráfico 1: Calidad del Servicio
calidad_servicio.view(ax=axes[0])
axes[0].set_title('Funciones de Pertenencia - Calidad del Servicio', 
                   fontsize=14, fontweight='bold')
axes[0].set_xlabel('Calidad del Servicio', fontsize=12)
axes[0].set_ylabel('Grado de Pertenencia (μ)', fontsize=12)
axes[0].legend(['Pobre', 'Promedio', 'Bueno'], loc='upper right')
axes[0].grid(True, alpha=0.3)

# Gráfico 2: Calidad de la Comida
calidad_comida.view(ax=axes[1])
axes[1].set_title('Funciones de Pertenencia - Calidad de la Comida', 
                   fontsize=14, fontweight='bold')
axes[1].set_xlabel('Calidad de la Comida', fontsize=12)
axes[1].set_ylabel('Grado de Pertenencia (μ)', fontsize=12)
axes[1].legend(['Mala', 'Decente', 'Excelente'], loc='upper right')
axes[1].grid(True, alpha=0.3)

# Gráfico 3: Propina (salida)
propina.view(ax=axes[2])
axes[2].set_title('Funciones de Pertenencia - Propina (Salida)', 
                   fontsize=14, fontweight='bold')
axes[2].set_xlabel('Propina (%)', fontsize=12)
axes[2].set_ylabel('Grado de Pertenencia (μ)', fontsize=12)
axes[2].legend(['Baja', 'Media', 'Alta'], loc='upper right')
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

print("\n✓ Gráficos de funciones de pertenencia generados")

# ====================================================================
# 4. DEFINIR REGLAS DIFUSAS
# ====================================================================

# Crear reglas difusas usando operadores AND/OR
regla1 = ctrl.Rule(calidad_servicio['pobre'] | calidad_comida['mala'], 
                   propina['baja'])
regla2 = ctrl.Rule(calidad_servicio['promedio'], 
                   propina['media'])
regla3 = ctrl.Rule(calidad_servicio['bueno'] | calidad_comida['excelente'], 
                   propina['alta'])

print("\n" + "="*60)
print("  REGLAS DIFUSAS DEFINIDAS")
print("="*60)
print("\nRegla 1: SI servicio es pobre O comida es mala")
print("         ENTONCES propina es baja")
print("\nRegla 2: SI servicio es promedio")
print("         ENTONCES propina es media")
print("\nRegla 3: SI servicio es bueno O comida es excelente")
print("         ENTONCES propina es alta")

# ====================================================================
# 5. CREAR SISTEMA DE CONTROL Y SIMULACIÓN
# ====================================================================

# Crear sistema de control
sistema_control = ctrl.ControlSystem([regla1, regla2, regla3])
sistema_simulacion = ctrl.ControlSystemSimulation(sistema_control)

print("\n✓ Sistema de control creado")

# ====================================================================
# 6. CALCULAR RESULTADO PARA VALORES ESPECÍFICOS
# ====================================================================

# CAMBIA ESTOS VALORES PARA PROBAR DIFERENTES ESCENARIOS
valor_servicio = 6.5  # Valor entre 0 y 10
valor_comida = 7.5    # Valor entre 0 y 10

print("\n" + "="*60)
print("  CÁLCULO DEL SISTEMA DIFUSO")
print("="*60)
print(f"\n📊 Valores de entrada:")
print(f"   • Calidad del Servicio: {valor_servicio}")
print(f"   • Calidad de la Comida: {valor_comida}")

# Asignar valores de entrada
sistema_simulacion.input['calidad_servicio'] = valor_servicio
sistema_simulacion.input['calidad_comida'] = valor_comida

# Calcular resultado
sistema_simulacion.compute()

# Obtener resultado (centroide)
resultado_propina = sistema_simulacion.output['propina']

print(f"\n🎯 RESULTADO (Defuzzificación por Centroide):")
print(f"   Propina recomendada: {resultado_propina:.2f}%")

# ====================================================================
# 7. CALCULAR GRADOS DE PERTENENCIA (FUZZIFICACIÓN)
# ====================================================================

print("\n" + "-"*60)
print("  FUZZIFICACIÓN - Grados de Pertenencia")
print("-"*60)

# Calcular grados para servicio
grado_servicio_pobre = fuzz.interp_membership(
    calidad_servicio.universe, 
    calidad_servicio['pobre'].mf, 
    valor_servicio
)
grado_servicio_promedio = fuzz.interp_membership(
    calidad_servicio.universe, 
    calidad_servicio['promedio'].mf, 
    valor_servicio
)
grado_servicio_bueno = fuzz.interp_membership(
    calidad_servicio.universe, 
    calidad_servicio['bueno'].mf, 
    valor_servicio
)

print(f"\nCalidad del Servicio ({valor_servicio}):")
print(f"  • Pobre:    {grado_servicio_pobre:.3f}")
print(f"  • Promedio: {grado_servicio_promedio:.3f}")
print(f"  • Bueno:    {grado_servicio_bueno:.3f}")

# Calcular grados para comida
grado_comida_mala = fuzz.interp_membership(
    calidad_comida.universe, 
    calidad_comida['mala'].mf, 
    valor_comida
)
grado_comida_decente = fuzz.interp_membership(
    calidad_comida.universe, 
    calidad_comida['decente'].mf, 
    valor_comida
)
grado_comida_excelente = fuzz.interp_membership(
    calidad_comida.universe, 
    calidad_comida['excelente'].mf, 
    valor_comida
)

print(f"\nCalidad de la Comida ({valor_comida}):")
print(f"  • Mala:      {grado_comida_mala:.3f}")
print(f"  • Decente:   {grado_comida_decente:.3f}")
print(f"  • Excelente: {grado_comida_excelente:.3f}")

# ====================================================================
# 8. VISUALIZAR RESULTADO CON CENTROIDE
# ====================================================================

fig, ax = plt.subplots(figsize=(12, 6))

# Graficar funciones de pertenencia de salida
ax.plot(propina.universe, propina['baja'].mf, 'r', linewidth=2, label='Baja')
ax.plot(propina.universe, propina['media'].mf, 'orange', linewidth=2, label='Media')
ax.plot(propina.universe, propina['alta'].mf, 'g', linewidth=2, label='Alta')

# Obtener la salida agregada
propina.view(sim=sistema_simulacion, ax=ax)

# Marcar el centroide con una línea vertical grande y visible
ax.axvline(x=resultado_propina, color='darkred', linewidth=4, 
           linestyle='--', label=f'Centroide: {resultado_propina:.2f}%')

# Añadir punto en el centroide
ax.plot(resultado_propina, 0, 'ro', markersize=15, 
        label='Punto del Centroide', zorder=5)

# Añadir texto con el valor del centroide
ax.text(resultado_propina, 0.5, f'  {resultado_propina:.2f}%', 
        fontsize=14, fontweight='bold', color='darkred',
        bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.7))

ax.set_title('SALIDA AGREGADA DEL SISTEMA DIFUSO + CENTROIDE', 
             fontsize=16, fontweight='bold', pad=20)
ax.set_xlabel('Propina (%)', fontsize=13)
ax.set_ylabel('Grado de Pertenencia (μ)', fontsize=13)
ax.legend(loc='upper right', fontsize=11)
ax.grid(True, alpha=0.3)
ax.set_ylim([0, 1.1])

plt.tight_layout()
plt.show()

print("\n✓ Gráfico de salida con centroide generado")

# ====================================================================
# 9. SUPERFICIE DE CONTROL (VISTA 3D)
# ====================================================================

print("\n" + "="*60)
print("  GENERANDO SUPERFICIE DE CONTROL 3D...")
print("="*60)

# Crear malla de valores
servicio_range = np.arange(0, 11, 0.5)
comida_range = np.arange(0, 11, 0.5)
superficie_propina = np.zeros((len(servicio_range), len(comida_range)))

# Calcular propina para cada combinación
for i, s in enumerate(servicio_range):
    for j, c in enumerate(comida_range):
        sistema_simulacion.input['calidad_servicio'] = s
        sistema_simulacion.input['calidad_comida'] = c
        sistema_simulacion.compute()
        superficie_propina[i, j] = sistema_simulacion.output['propina']

# Crear gráfico 3D
from mpl_toolkits.mplot3d import Axes3D

fig = plt.figure(figsize=(14, 10))
ax = fig.add_subplot(111, projection='3d')

# Crear malla
X, Y = np.meshgrid(comida_range, servicio_range)

# Graficar superficie
surf = ax.plot_surface(X, Y, superficie_propina, cmap='viridis', 
                       edgecolor='none', alpha=0.9)

# Marcar el punto calculado
ax.scatter([valor_comida], [valor_servicio], [resultado_propina], 
           color='red', s=200, marker='o', 
           label=f'Punto calculado: {resultado_propina:.2f}%')

# Configurar etiquetas
ax.set_xlabel('Calidad de la Comida', fontsize=12, labelpad=10)
ax.set_ylabel('Calidad del Servicio', fontsize=12, labelpad=10)
ax.set_zlabel('Propina (%)', fontsize=12, labelpad=10)
ax.set_title('SUPERFICIE DE CONTROL DEL SISTEMA DIFUSO', 
             fontsize=14, fontweight='bold', pad=20)

# Añadir barra de color
fig.colorbar(surf, shrink=0.5, aspect=5, label='Propina (%)')
ax.legend(fontsize=10)

plt.tight_layout()
plt.show()

print("\n✓ Superficie de control 3D generada")

# ====================================================================
# 10. RESUMEN FINAL
# ====================================================================

print("\n" + "="*60)
print("  RESUMEN DEL SISTEMA DE LÓGICA DIFUSA")
print("="*60)
print(f"""
📌 ENTRADAS:
   • Calidad del Servicio: {valor_servicio}
   • Calidad de la Comida: {valor_comida}

🎯 SALIDA (Defuzzificación por Centroide):
   • Propina Recomendada: {resultado_propina:.2f}%

📊 MÉTODO:
   • Fuzzificación: Cálculo de grados de pertenencia
   • Inferencia: Aplicación de reglas difusas (3 reglas)
   • Agregación: Operador MAX para combinar salidas
   • Defuzzificación: Método del centroide

✅ Sistema completamente funcional
""")

print("="*60)
print("  FIN DEL ANÁLISIS")
print("="*60)
