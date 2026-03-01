import marimo

__generated_with = "0.20.2"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    import matplotlib
    import matplotlib.pyplot as plt
    import numpy as np

    return mo, pd, plt


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Group Assignment: Good, Bad, Ugly Figures
    #By : Mari Anderson, Elijah _____, Jamie Margulies
    """)
    return


@app.cell
def _(pd, plt):
    #Beautiful Figure -- Edited by Mari Anderson and _____
    #set inital params
    plt.rcParams['font.family'] = 'Calibri'
    #pull data
    thermodata = pd.read_csv("ThermoPropertiesSMILES_SS.csv")
    thermodata
    bp = thermodata['boiling point (K)']
    mw = thermodata['molweight']
    af = thermodata['acentric factor']

    #plot nicely
    plt.scatter(bp, mw, c=af, cmap = 'inferno_r', marker ='o', alpha = 0.5, s= 50, edgecolors='black', linewidth = 0.5)
    plt.xlabel('Boiling Point')
    plt.ylabel('Molecular Weight')
    plt.title('Boiling Point vs Molecular Weight, Colored by Acentric Factor')

    cbar = plt.colorbar()
    cbar.set_label('Acentric Factor')

    plt.show()
    return (thermodata,)


@app.cell
def _(plt, thermodata):
    # Ugly/Bad/Wrong Figure -- Edited by Jamie Margulies and by Mari Anderson and _____
    #set inital params
    plt.rcParams['font.family'] = 'comic sans ms'
    #pull data
    #thermodata = pd.read_csv("ThermoPropertiesSMILES_SS.csv")
    thermodata
    # get rid of anything whith a boiling point above room temperature
    bprtset = thermodata.loc[thermodata['boiling point (K)'] <= 298.15] 
    bprt = bprtset['boiling point (K)']
    ctrt = bprtset['critical temperature (K)']
    mwrt = bprtset['molweight']
    afrt = bprtset['acentric factor']


    #plot nicely
    plt.scatter(mwrt, afrt, c=ctrt, s=bprt, cmap = 'rainbow', marker ='^', alpha = 0.7, edgecolors='black', linewidth = 0.2)
    plt.xlabel('mwrt')
    plt.ylabel('afrt')
    plt.title('mwrt vs afrt, ctrt, and bprt')

    clbar = plt.colorbar()
    clbar.set_label('ctrt')

    plt.show()
    return


if __name__ == "__main__":
    app.run()
