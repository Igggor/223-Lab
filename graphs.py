from data import *

def make_graph(N: np.ndarray, light: np.ndarray, dark: np.ndarray, title: str, xlabel: str, ylabel: str, labda: float = None):
    plt.figure(figsize=(10, 6))
    
    # Исходные точки
    plt.plot(N, light, 'o', label="Light (данные)", markersize=6, color='blue', alpha=0.6)
    plt.plot(N, dark, 'o', label="Dark (данные)", markersize=6, color='red', alpha=0.6)
    
    # МНК для light
    coefficients_light = np.polyfit(N, light, 1)
    poly_light = np.poly1d(coefficients_light)
    x_fit = np.linspace(min(N), max(N), 100)
    plt.plot(x_fit, poly_light(x_fit), 'b-', label=f"Light МНК: y = {coefficients_light[0]:.3f}x + {coefficients_light[1]:.3f}", linewidth=2)
    
    # МНК для dark
    coefficients_dark = np.polyfit(N, dark, 1)
    poly_dark = np.poly1d(coefficients_dark)
    plt.plot(x_fit, poly_dark(x_fit), 'r-', label=f"Dark МНК: y = {coefficients_dark[0]:.3f}x + {coefficients_dark[1]:.3f}", linewidth=2)
    
    # Расчет R² для оценки качества аппроксимации
    def r_squared(y_true, y_pred):
        ss_res = np.sum((y_true - y_pred) ** 2)
        ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
        return 1 - (ss_res / ss_tot) if ss_tot != 0 else 0
    
    light_pred = poly_light(N)
    dark_pred = poly_dark(N)
    
    r2_light = r_squared(light, light_pred)
    r2_dark = r_squared(dark, dark_pred)
    
    # Заголовок с информацией о качестве аппроксимации
    if labda is not None:
        plt.title(f"{title}\nLight R = {(coefficients_light[0]/labda):.4f}, Dark R = {(2 * coefficients_dark[0]/labda):.4f}", fontsize=12)
    else:
        plt.title(f"{title}\nLight R² = {r2_light:.4f}, Dark R² = {r2_dark:.4f}", fontsize=12)
    
    plt.xlabel(xlabel)
    plt.xlim(0, max(N) + 1)
    plt.ylim(0, max(max(light), max(dark)) + 10)
    plt.ylabel(ylabel)
    plt.legend(loc='best')
    plt.grid(True, alpha=0.3)
    
    plt.savefig(f"imgs/{title.replace(' ', '_').lower()}.png")
    plt.show()
    
    # Возвращаем коэффициенты для возможного дальнейшего использования
    return {
        'light': {'coefficients': coefficients_light, 'r_squared': r2_light},
        'dark': {'coefficients': coefficients_dark, 'r_squared': r2_dark}
    }


if __name__ == "__main__":
    """Биения"""
    # make_graph(N_T1, np.abs(light_T1-light_T1[0])**2, np.abs(dark_T1-dark_T1[0])**2, "Биения T1", "N", "Радиус кольца (мкм)")
    # make_graph(N_T2, np.abs(light_T2-light_T2[0])**2, np.abs(dark_T2-dark_T2[0])**2, "Биения T2", "N", "Радиус кольца (мкм)")
    """-------------------"""
    

    """Фильтры"""
    """Yellow filter"""
    make_graph(N_Y, np.abs(light_Y-light_Y[0])**2, np.abs(dark_Y-dark_Y[0])**2, "Желтый фильтр", "N", "Радиус кольца (мкм)", labda=0.57907)
    """Green filter"""
    make_graph(N_G, np.abs(light_G-light_G[0])**2, np.abs(dark_G-dark_G[0])**2, "Зеленый фильтр", "N", "Радиус кольца (мкм)", labda=0.54607)
    """-------------------"""
    
    # make_graph(N_B, np.abs(light_B-light_B[0])**2, np.abs(dark_B-dark_B[0])**2, "Blue Diffraction", "N", "Angle (degrees)")
    # make_graph(N_R, np.abs(light_R-light_R[0])**2, np.abs(dark_R-dark_R[0])**2, "Red Diffraction", "N", "Angle (degrees)")
