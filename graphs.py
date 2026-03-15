from data import *

def make_graph(N: np.ndarray, light: np.ndarray, dark: np.ndarray, title: str, xlabel: str, ylabel: str, labda: float = None, is_diode: bool = False):
    plt.figure(figsize=(10, 6))
    
    # Исходные точки
    plt.plot(N, light, 'o', label="Light (данные)", markersize=6, color='blue', alpha=0.6)
    plt.plot(N, dark, 'o', label="Dark (данные)", markersize=6, color='red', alpha=0.6)
    
    # МНК для light
    coefficients_light = np.polyfit(N, light, 1)
    poly_light = np.poly1d(coefficients_light)
    x_fit = np.linspace(min(N), max(N), 100)
    plt.plot(x_fit, poly_light(x_fit), 'b-', label=f"Light МНК: y = {coefficients_light[0]:.0f}N + {coefficients_light[1]:.0f}", linewidth=2)
    
    # МНК для dark
    coefficients_dark = np.polyfit(N, dark, 1)
    poly_dark = np.poly1d(coefficients_dark)
    plt.plot(x_fit, poly_dark(x_fit), 'r-', label=f"Dark МНК: y = {coefficients_dark[0]:.0f}N + {coefficients_dark[1]:.0f}", linewidth=2)
    
    # Расчет R / labda
    def r(y_true, y_pred):
        ss_res = np.sum((y_true - y_pred) ** 2)
        ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
        return 1 - (ss_res / ss_tot) if ss_tot != 0 else 0
    
    light_pred = poly_light(N)
    dark_pred = poly_dark(N)
    
    r_light = r(light, light_pred)
    r_dark = r(dark, dark_pred)
    
    # Заголовок с информацией о качестве аппроксимации
    if labda is not None:
        plt.title(f"{title}\nLight R = {(coefficients_light[0]/labda * 10 ** -4):.2f} см, Dark R = {(coefficients_dark[0]/labda * 10 ** -4):.2f} см", fontsize=12)
    
    if is_diode:
        R = 7 * 10 ** 4
        lambda_light = coefficients_light[0]/R * 1000
        lambda_dark = coefficients_dark[0]/R * 1000
        plt.title(f"{title}\nLight: λ = {(lambda_light):.0f} нм, Δλ = {(lambda_light / len(N)):.1f} нм. Dark: λ = {(lambda_dark):.0f} нм, Δλ = {(lambda_light / len(N)):.1f} нм.", fontsize=12)
    
    # else:
    #     plt.title(f"{title}\nLight R = {r2_light:.4f}, Dark R = {r2_dark:.4f}", fontsize=12)
    
    plt.xlabel(xlabel)
    plt.xlim(0, max(N) + 1)
    plt.ylim(0, max(max(light), max(dark)) + 10)
    plt.ylabel(ylabel)
    plt.legend(loc='best')
    plt.grid(True, alpha=0.3)
    
    plt.savefig(f"imgs/{title.replace(' ', '_').lower()}.png")
    # plt.show()
    
    # Возвращаем коэффициенты для возможного дальнейшего использования
    return {
        'light': {'coefficients': coefficients_light, 'r': r_light},
        'dark': {'coefficients': coefficients_dark, 'r': r_dark}
    }


if __name__ == "__main__":

    """Фильтры"""
    """Yellow filter"""
    make_graph(N_Y, np.abs(light_Y-light_Y[0])**2, np.abs(dark_Y-dark_Y[0])**2, "Желтый фильтр", "N", "Квадрат радиуса кольца (мкм²)", labda=0.57907)
    """Green filter"""
    make_graph(N_G, np.abs(light_G-light_G[0])**2, np.abs(dark_G-dark_G[0])**2, "Зеленый фильтр", "N", "Квадрат радиуса кольца (мкм²)", labda=0.54607)
    """-------------------"""


    """Diodes"""
    make_graph(N_B, np.abs(light_B-light_B[0])**2, np.abs(dark_B-dark_B[0])**2, "Синий светодиод", "N", "Квадрат радиуса кольца (мкм²)", is_diode=True)
    make_graph(N_R, np.abs(light_R-light_R[0])**2, np.abs(dark_R-dark_R[0])**2, "Красный светодиод", "N", "Квадрат радиуса кольца (мкм²)", is_diode=True)
