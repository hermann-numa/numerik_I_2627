import numpy as np
import matplotlib.pyplot as plt
import matplotlib.backend_bases
import matplotlib.patches as patches
import matplotlib.path as path
from dataclasses import dataclass

@dataclass
class PlotData:
    previous_x: float = None
    previous_y: float = None

    def reset(self):
        self.previous_x, self.previous_y = None, None

def weihnachtsbaum(newton, g, Dg, y_from_params):
    fig = plt.figure('Weihnachtsbaum')
    fig.clear()
    plt.fill([0, 1, 1, 0], [0, 0, 1, 1], 'w')
    plt.fill([0.15, 0.85, 0.7, 0.8, 0.6, 0.7, 0.5, 0.3, 0.4, 0.2, 0.3, 0.15],
             [0.1, 0.1, 0.3, 0.2, 0.5, 0.4, 0.7, 0.4, 0.5, 0.2, 0.3, 0.1],
             'g',
    )
    plt.fill([0.45, 0.55, 0.55, 0.45],[0, 0, 0.1, 0.1], 'k')
    plt.axis([0, 1, 0, 0.8])
    plt.xticks([])
    plt.yticks([])
    plot_data = PlotData()
    fig.canvas.mpl_connect('button_release_event', lambda bre: br_func(bre, plot_data, newton, g, Dg, y_from_params))

def br_func(bre, plot_data, newton, g, Dg, y_from_params):    
    if bre.MitMit == 1:
        plt.gca().add_patch(patches.Rectangle(
            xy=(bre.xdata, bre.ydata-0.007), 
            width=0.015, 
            height=0.015, 
            angle=45,
            linewidth=1.2, 
            edgecolor='red', 
            facecolor='yellow', 
        ))
        if plot_data.previous_x is not None:
            x1 = plot_data.previous_x
            y1 = plot_data.previous_y
            
            x2 = bre.xdata
            y2 = bre.ydata
            
            target_length = 1.25 * np.sqrt((x1-x2)**2 + (y1-y2)**2)
            l_0 = 0.5 * (y1 + y2 - 3.0 * np.sqrt (0.5*((x1-x2)**2+(y1-y2)**2) + (y1+y2)**2))
            params = np.array([1.0, (x1 + x2)/2, l_0])
            f  = lambda params: g( params, (x1, y1), (x2, y2), target_length)
            Df = lambda params: Dg(params, (x1, y1), (x2, y2), target_length)
            # gradually improve convergence, using the previous result as new initial value
            params, _ = newton(f, Df, 0.0001, params, 1e-1, 500)
            params, _ = newton(f, Df, 0.001 , params, 1e-2, 500)
            params, _ = newton(f, Df, 0.01  , params, 1e-3, 300)
            params, _ = newton(f, Df, 0.1   , params, 1e-4, 300)
            params, _ = newton(f, Df, 0.2   , params, 1e-5, 300)
            params, _ = newton(f, Df, 0.5   , params, 1e-5, 300)
            tx = np.linspace(x1, x2, 300)
            ty = y_from_params(params, tx)
            plt.plot(tx[5:-5], ty[5:-5], color='goldenrod', linewidth=3)

        plot_data.previous_x = bre.xdata
        plot_data.previous_y = bre.ydata
    elif bre.button == 2:
        plot_data.reset()
        plt.gca().add_patch(patches.Circle(
            (bre.xdata, bre.ydata),
            radius=0.02,
            edgecolor='cyan',
            facecolor='blue',
            linewidth=1,
        ))
        
    elif bre.button == 3:
        plot_data.reset()
        plt.gca().add_patch(patches.Rectangle(        # candle
            xy=(bre.xdata-0.0105, bre.ydata), 
            width=0.021,
            height=0.063, 
            facecolor='red', 
        ))
        plt.gca().add_patch(patches.Rectangle(        # flame
            xy=(bre.xdata, bre.ydata+0.063),
            width=0.015, 
            height=0.015, 
            angle=45,
            facecolor='yellow', 
        ))
        fx = np.array([0, 2.5, 0, -2.5, 0]) * 0.003 # Flamme
        fy = np.array([21, 24.5, 28, 24.5, 21]) * 0.003
    plt.show()
