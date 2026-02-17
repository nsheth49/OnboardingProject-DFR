# OnboardingProject-DFR

WHAT MY CODE DOES?
--> My python code processes, cleans, and visualizes CAN data, which is typically collected from a vehicle's engine control unit. To enhance my final products and help me in this project, I am using three libraries: pandas, matplotlib, and seaborn. These libraries make data analysis, creating visuals, and graphing easier and time efficient. Firstly, my code reads the csv file. Then, with the support of the Pandas libraries, I do a extensive data cleaning and preprocessing. I converted the raw timestamp into a readable format, removed any leading or trailing spaces in the column names or text data using the built-in strip() function, removed duplicate rows, handled missing values or all-zero columns, and filtered out obvious outliers. Moving on, my code analyzes the improved dataset for some insights and key statistics. For example, if there is a high correlation between RPM and the wheel speed, that usually indicated that the car is in gear. Moreover, I created a correlatiion matrix to calculate how different variables relate to each other, normalized time, and did aggregation due to the high frequency of the CAN data. Next, to visualize these statistics and calculated values, I created two types of graphs: line and scatter plots using matplotlib.

WHAT CONCLUSIONS CAN BE MADE?
--> Based on the code and graphs, it can be concluded that the RPM and TPS are strongly positively correlated, meaning when the driver opens the throttle more, the engine speed tends to increase. RPM and wheel driven #1 are also strongly positively correlated, indicating that as the engine speed rises, the driven wheel speed increases as well. Lastly, the TPS and driven wheel speed #1 are mostly moderately positively correlated, so that means more throttle can be usually associated with higher vehicle speed. Furthermore, the per-second averages of RPM, TPS, and MAP show these signals are relatively smooth over time after aggregation. Looking at each graph individually, the line plot demonstrates how throttle changes cause changes in engine speed and pressure during the drive. The scatter plot shows a clear upward cloud, vividly showing the strong positive correlation and indicating consistent coupling between engine and wheel speed. 

![correlation matrix](CorrelationMatrix.png)
![line plot graph](LinePlotGraph.png)
![scatter plot graph](ScatterPlotGraph.png)


