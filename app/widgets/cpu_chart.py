# from PySide6.QtCore import Qt
# from PySide6.QtGui import QPainter
# from PySide6.QtWidgets import QWidget, QVBoxLayout

# from PySide6.QtCharts import (
#     QChart,
#     QChartView,
#     QLineSeries,
#     QValueAxis,
# )

# class CpuChart(QWidget):

#     def __init__(self):
#         super().__init__()

#         self.series = QLineSeries()

#         self.chart = QChart()
#         self.chart.addSeries(self.series)
#         self.chart.legend().hide()
#         self.chart.setTitle("CPU Usage")

#         # Axes (IMPORTANT)
#         self.axis_x = QValueAxis()
#         self.axis_x.setRange(0, 60)
#         self.axis_x.setLabelFormat("%d")

#         self.axis_y = QValueAxis()
#         self.axis_y.setRange(0, 100)
#         self.axis_y.setLabelFormat("%d")

#         self.chart.addAxis(self.axis_x, Qt.AlignBottom)
#         self.chart.addAxis(self.axis_y, Qt.AlignLeft)

#         self.series.attachAxis(self.axis_x)
#         self.series.attachAxis(self.axis_y)

#         self.chart_view = QChartView(self.chart)
#         self.chart_view.setRenderHint(QPainter.Antialiasing)

#         layout = QVBoxLayout(self)
#         layout.addWidget(self.chart_view)

#         self.data = []

#     def update_chart(self, value):

#         self.data.append(value)

#         if len(self.data) > 60:
#             self.data.pop(0)

#         self.series.clear()

#         for x, y in enumerate(self.data):
#             self.series.append(x, y)