import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.DataFrame({
    "x": np.arange(10),
    "y": np.random.randint(1, 50, 10)
})
print(data)
plt.plot(data["x"], data["y"])
plt.show()