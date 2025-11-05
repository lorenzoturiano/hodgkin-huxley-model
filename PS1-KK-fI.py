import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

class KrinskyKoroz():
    """Full Krinsky-Koroz Model implemented in Python"""

    C_m  =   1.0
    """membrane capacitance, in uF/cm^2"""

    g_Na = 120.0
    """Sodium (Na) maximum conductance, in mS/cm^2"""

    g_K  =  36.0
    """Postassium (K) maximum conductance, in mS/cm^2"""

    g_L  =   0.3
    """Leak maximum conductance, in mS/cm^2"""

    E_Na =  50.0
    """Sodium (Na) Nernst reversal potential, in mV"""

    E_K  = -77.0
    """Postassium (K) Nernst reversal potential, in mV"""

    E_L  = -54.387
    """Leak Nernst reversal potential, in mV"""

    t = np.arange(0.0, 700.0, 0.01)
    """ The time to integrate over """

    t_start = 100
    t_end = 600
    time_interval = t_end - t_start

    I_app = 0
    """ Applied current """
    
    def alpha_m(self, V):
        """Na channel activation gate opening rate. Function of membrane voltage"""
        return 0.1*(V+40.0)/(1.0 - np.exp(-(V+40.0) / 10.0))

    def beta_m(self, V):
        """Na channel activation gate closing rate. Function of membrane voltage"""
        return 4.0*np.exp(-(V+65.0) / 18.0)
    
    def m_inf(self, V):
        """ fill in """
        return self.alpha_m(V) / (self.alpha_m(V) + self.beta_m(V))

    def alpha_h(self, V):
        """Na channel inactivation gate opening rate. Function of membrane voltage"""
        return 0.07*np.exp(-(V+65.0) / 20.0)

    def beta_h(self, V):
        """Na channel inactivation gate closing rate. Function of membrane voltage"""
        return 1.0/(1.0 + np.exp(-(V+35.0) / 10.0))

    def alpha_n(self, V):
        """K channel activation gate opening rate. Function of membrane voltage"""
        return 0.01*(V+55.0)/(1.0 - np.exp(-(V+55.0) / 10.0))

    def beta_n(self, V):
        """K channel activation gate closing rate. Function of membrane voltage"""
        return 0.125*np.exp(-(V+65) / 80.0)

    def I_Na(self, V, n):
        """
        Membrane current (in uA/cm^2)
        Sodium 
        |  :param V:
        |  :param n:
        |  :return:
        """
        m = self.m_inf(V)
        return self.g_Na * m**3 * (1-n) * (V - self.E_Na)

    def I_K(self, V, n):
        """
        Membrane current (in uA/cm^2)
        Potassium 
        |  :param V:
        |  :param h:
        |  :return:
        """
        return self.g_K  * n**4 * (V - self.E_K)

    def I_L(self, V):
        """
        Membrane current (in uA/cm^2)
        Leak
        |  :param V:
        |  :return:
        """
        return self.g_L * (V - self.E_L)

    def I_inj(self, t):
        """
        External Current
        |  :param t: time
        |  :return: step up to 10 uA/cm^2 at t>100
        |           step down to 0 uA/cm^2 at t>600
        """
        return self.I_app*(t>100) - self.I_app*(t>600)

    @staticmethod
    def dALLdt(X, t, self):
        """
        Integrate

        |  :param X:
        |  :param t:
        |  :return: calculate membrane potential & activation variables
        """
        V, n = X

        dVdt = (self.I_inj(t) - self.I_Na(V, n) - self.I_K(V, n) - self.I_L(V)) / self.C_m
        dndt = self.alpha_n(V)*(1.0-n) - self.beta_n(V)*n
        return dVdt, dndt
    
    def countActionPotentials(self, V, th):
        valid = 1
        count = 0
        l = len(V)

        for i in range(l):
            if V[i] > th and V[i+1] > V[i] and valid == 1:
                count += 1
                valid = 0
            
            if V[i] < th and V[i-1] > th and valid == 0:
                valid = 1

        return count


    def Main(self):
        """
        Main demo for the Krinsky Koroz neuron model
        """
        freqs = []
        I_min, I_max, dI = 0.0, 50.0, 1.0
        I_values = np.arange(I_min, I_max + dI, dI)

        for intensity in I_values:
            self.I_app = intensity
            X = odeint(self.dALLdt, [-65, 0.32], self.t, args=(self,))
            V = X[:,0]
            n = X[:,1]
            ina = self.I_Na(V, n)
            ik = self.I_K(V, n)
            il = self.I_L(V)

            threshold = 0
            num_action_potentials = self.countActionPotentials(V, threshold)
            freq = num_action_potentials / self.time_interval
            freqs.append(freq)

        # plot f–I curve
        plt.figure()
        plt.plot(I_values, freqs, marker='o')
        plt.xlabel('Injected current I_app (µA/cm²)')
        plt.ylabel('Firing rate f (Hz)')
        plt.title('f-I Curve')
        plt.grid(True)
        plt.show()



if __name__ == '__main__':
    runner = KrinskyKoroz()
    runner.Main()
