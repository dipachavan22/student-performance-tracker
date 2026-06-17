#!C:/Python310/python.exe
import cgi
import cgitb
cgitb.enable()
print("Content-Type:text/html; charset=utf-8\n")
marathi = '90';
english = '90';

print("""
<html>
  <head>
    <script type="text/javascript" src="https://www.gstatic.com/charts/loader.js"></script>
    <script type="text/javascript">
      google.charts.load('current', {'packages':['corechart']});
      google.charts.setOnLoadCallback(drawChart);
      google.charts.setOnLoadCallback(drawChart1);

      function drawChart() {

        var data = google.visualization.arrayToDataTable([
          ['Subject', 'Marks'],
          ['marathi',"""+ marathi +"""],
          ['english', """+ english +"""],
          ['hindi',  48],
          ['maths', 40]
          
        ]);

        var options = {
          title: 'My subject marks'
        };

        var chart = new google.visualization.PieChart(document.getElementById('piechart'));

        chart.draw(data, options);
      }
      function drawChart1() {

        var data1 = google.visualization.arrayToDataTable([
          ['Subject', 'Marks'],
          ['marathi', 50],
          ['english',  85],
          ['hindi',  78],
          ['maths', 40]
          
        ]);

        var options1 = {
          title: 'My subject marks'
        };

        var chart = new google.visualization.PieChart(document.getElementById('piechart1'));

        chart.draw(data1, options1);
      }
    </script>
  </head>
  <body>
    <div id="piechart" style="width: 900px; height: 500px;"></div>
    <div id="piechart1" style="width: 900px; height: 500px;"></div>
  </body>
</html>
""")