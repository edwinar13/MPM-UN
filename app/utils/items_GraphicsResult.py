"""Este módulo contiene las clases para objetos relacionados con graphics view, scene e item.

class:
    : PointItem
    : GraphicsViewDraw
    : GraphicsSceneDraw

"""

from typing import Optional
from PySide6.QtCore import*
from PySide6.QtGui import*
from PySide6.QtWidgets import*

from utils.general_functions import format_number, result_key, colorbar_title, SCALAR_RESULTS
from config import config_manager
import sys
import weakref
import math

# Escala "Amarillo-Rojo" (como YlOrRd de matplotlib): (posición, (r, g, b))
YLORRD = ((0.0, (255, 255, 204)), (0.25, (254, 217, 118)), (0.5, (253, 141, 60)),
          (0.75, (227, 26, 28)), (1.0, (128, 0, 38)))


def color_ylorrd(fraction):
    """Color de la escala Amarillo-Rojo para una fracción entre 0 y 1."""
    fraction = min(max(fraction, 0.0), 1.0)
    for (p0, c0), (p1, c1) in zip(YLORRD, YLORRD[1:]):
        if fraction <= p1:
            w = (fraction - p0) / (p1 - p0)
            return QColor(*(round(a + w * (b - a)) for a, b in zip(c0, c1)))
    return QColor(*YLORRD[-1][1])



class TextNoMpItem(QGraphicsItem):

    def __init__(self, node:str, coordinatesX:float, coordinatesY:float):        
        QGraphicsItem.__init__(self)
        self.setFlag(QGraphicsItem.ItemIgnoresTransformations)
                
        # Configura el color del texto según el tema
        config_manager.signalThemeChanged.connect(self.signalThemeChanged)
        self.signalThemeChanged(config_manager.getTheme())
        self.node = f'MP{node}'
        self.setTextResult()
        self.coordenates = QPointF(coordinatesX,coordinatesY)
        self.newPos(self.coordenates)
        self.font = QFont("Ubuntu")
        self.font.setWeight(QFont.Bold)
        self.font.setPointSize(12)  # Increase the font size here
        
        self.font_value = QFont("Monospace")
        self.font_value.setWeight(QFont.Normal)
        self.font_value.setPointSize(11)  # Increase the font size here
        
        self.seprate_text = 8
        
        '''
        self.font.setCapitalization(QFont.AllUppercase)
        self.font.setLetterSpacing(QFont.AbsoluteSpacing, 1)
        '''

    def signalThemeChanged(self, theme: str):   
        if theme == "dark":
            color = QColor("#fff")
        else:
            color = QColor("#000")            
        self.pen = QPen(color)
        self.update()

    def newPos(self, pos:QPointF|QPoint):
        self.coordenates = pos
        self.setPos(pos)
        
    def setTextResult(self, text:str=""):
        self.text = f'{text}'
        self.update()
        
    def setSize(self, size:int):
        self.font.setPointSize(size)
        self.font_value.setPointSize(size-2)
        self.seprate_text = int(size*2/3)        
        self.update()
    
    def getNode(self):
        return self.node
        
        
    def boundingRect(self) -> QRectF:
        size = 0.1
        return QRectF(-size, -size,
                             2*size, 2*size)

    def paint(self, painter: QPainter, option: QStyleOptionGraphicsItem, widget: QWidget = ...) -> None:
        painter.setPen(self.pen)
        painter.setFont(self.font)

        fm_node = QFontMetrics(self.font)
        node_width = fm_node.horizontalAdvance(self.node)

        if self.text:
            # dos líneas: ID arriba, valor abajo
            painter.drawText(QPointF(-node_width / 2, -self.seprate_text), self.node)
            painter.setFont(self.font_value)
            fm_val = QFontMetrics(self.font_value)
            text_width = fm_val.horizontalAdvance(self.text)
            painter.drawText(QPointF(-text_width / 2, self.seprate_text), self.text)
        else:
            # solo ID: centrado verticalmente sobre el punto
            painter.drawText(QPointF(-node_width / 2, fm_node.ascent() / 2), self.node)
  
        '''
        painter.setPen(self.pen)    
        painter.setFont(self.font)         
        painter.drawText(QPointF(0, -self.seprate_text), self.node)
        painter.setFont(self.font_value)   
        painter.drawText(QPointF(0, self.seprate_text), self.text)
        '''

class CircleMpItem(QGraphicsItem):
    COLOR_1A = "#e8ca7b"
    COLOR_1B = "#a8821d"

    COLOR_2A = "#a89565"
    COLOR_2B = "#594c2b"
    def __init__(self, radius:float, color:str, coordinatesX:float, coordinatesY:float):
        QGraphicsItem.__init__(self)

        #self.setFlag(QGraphicsItem.ItemIgnoresTransformations)
        
        self.color_default = QColor(color)
        self.radius = radius
        self.coordenates = QPointF(coordinatesX,coordinatesY)
        self.newPos(self.coordenates)       

        self.setColorDefault()
        self.pen = QPen(QColor('#55555500'), 0, Qt.SolidLine)
            

    #:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
    def setRadius(self, radius:float):
        self.radius = radius        
        self.update()
    
    def setColor(self, brush:QBrush):
        self.brush = brush
        self.update()
    
    def setColorDefault(self):
        
        self.setColor(QBrush(self.color_default))
    
    def setColorBicolor(self, random_color_bicolor):
        if random_color_bicolor != 1:
            color_a = self.COLOR_1A
            color_b = self.COLOR_1B
        else:
            color_a = self.COLOR_2A
            color_b = self.COLOR_2B
        gradient = QRadialGradient(self.radius / 4, self.radius / 2,
                        self.radius, self.radius / 2, self.radius / 2)
        gradient.setColorAt(0, QColor(color_a))
        gradient.setColorAt(1, QColor(color_b))
        self.brush = QBrush(gradient)
        self.update()

    def newPos(self, pos:QPointF|QPoint):
        self.coordenates = pos
        self.setPos(pos)        
        
    def boundingRect(self):
        return QRectF(-self.radius,-self.radius,self.radius*2,self.radius*2)
    
    def paint(self, painter, option, widget):    
        
        painter.setPen(self.pen)
        painter.setBrush(self.brush)
        painter.drawEllipse(QPointF(0, 0), self.radius, self.radius)


class ArrowMpItem(QGraphicsItem):
    def __init__(self, size_base:float, coordinatesX:float, coordinatesY:float):
        QGraphicsItem.__init__(self)
            
        self.coordenates = QPointF(coordinatesX,coordinatesY)
        self.newPos(self.coordenates) 

        self.arrow = QPolygonF()
        self.size_base = size_base
        self.scale_value = 0
        self.angle = 0

        self.setColor('#55555500')        
       
    def setArrowSize(self, size_base:float):  
        self.size_base = size_base
        self.updateArrow()
        self.update()

    def setArrowValue(self, scale:float):
        self.scale_value = scale
        self.updateArrow()
        self.update()

    def setAngleArrow(self, angle:float):
        self.angle = angle
        self.update()

    def updateArrow(self):  
        size = self.size_base
        value = self.scale_value
        self.arrow.clear() 

        base_points = [ (0, 0.15), (-0.1, 0.4), (1, 0), (-0.1, -0.4), (0, -0.15), ((-3*value), -0.15), ((-3*value), 0.15) ]
        if value < 0.1:
          size = size * value * 10
        # Multiplicamos cada coordenada por size_base para escalar la flecha
        for x, y in base_points:
            self.arrow.append(QPointF(x * size, y * size))

    def setColor(self, color:str):
        self.brush = QBrush(QColor(color))
        self.pen = QPen(QColor(color), 0, Qt.SolidLine)
        self.update()
       
    def newPos(self, pos:QPointF|QPoint):
        self.coordenates = pos
        self.setPos(pos)
        
    def boundingRect(self):
        return QRectF(-0.1,-0.1,0.2,0.2)
    
    def paint(self, painter, option, widget):
        painter.rotate(self.angle)
        painter.setPen(self.pen)
        painter.setBrush(self.brush)
        painter.drawPolygon(self.arrow)
       





"""

class ItemResultBaseMeshBack(QGraphicsItem):
    COLOR_A = "#bbb"
    COLOR_B = "#666"
    COLOR_C = "#aaa"
    RADIUS = 1
    def __init__(self, x, y, width, height):
        QGraphicsItem.__init__(self)

        self.color_a = self.COLOR_A
        self.color_b = self.COLOR_B
        self.color_c = self.COLOR_C
        self.corner_radius = self.RADIUS * (width/50)

        self.x = x
        self.y = y
        self.width = width
        self.height = height

        gradient = QLinearGradient(0, 0, 0, self.height)
        gradient.setColorAt(0, QColor(self.color_a))
        gradient.setColorAt(1, QColor(self.color_b))

        # Establecer el gradiente como el fondo de la vista
        self.brush = QBrush(gradient)
        self.pen = QPen(QColor(self.color_c), 0, Qt.SolidLine)

        # Crear una sombra difusa
        self.shadow_effect = QGraphicsDropShadowEffect()
        self.shadow_effect.setColor(QColor("#999"))
        self.shadow_effect.setBlurRadius(40)
        self.shadow_effect.setOffset(3, 3)

        # Aplicar la sombra al item
        self.setGraphicsEffect(self.shadow_effect)
        self.setZValue(100) 

    def boundingRect(self):
        return QRectF(self.x - (self.width ), self.y - (self.height / 10), self.width * 3, self.height / 10)

    def paint(self, painter, option, widget):
        painter.setPen(self.pen)
        painter.setBrush(self.brush)

        # Especifica el radio de las esquinas curvas (10 en este ejemplo, pero puedes ajustarlo a tu gusto)
        
        painter.drawRoundedRect(self.boundingRect(), self.corner_radius, self.corner_radius)

"""     


class TextResultItem(QGraphicsItem):

    TYPE = "Text"
    COLOR = QColor("#555")
    FONT_SIZE = 5

    def __init__(self, text:str, coordinatesX, coordinatesY):
        QGraphicsItem.__init__(self)
        
        #self.setFlag(QGraphicsItem.ItemIgnoresTransformations)

        self.item_type = self.TYPE
        self.color = self.COLOR
        self.text = str(text)
        self.position = QPointF(coordinatesX,coordinatesY)
        self.newPos(self.position)
        self.pen = QPen(self.color)
        self.font = QFont("Times", self.FONT_SIZE)
        # centrar texto
        width = self.boundingRect().width()
        height = self.boundingRect().height()
        self.coor = QPointF(height/2, -height/2)
        self.coor = QPointF(-width/2, -height/2)


    def setColor(self, color):
        self.color = QColor(color)
        self.pen = QPen(self.color)
        
    def setSize(self, size):
        self.font = QFont("Times", size)


    def newPos(self, pos:QPointF|QPoint):       
        self.position = pos 
        self.setPos(pos)
        
    def setText(self, text):
        self.text = str(text)
        self.update()

    def boundingRect(self) -> QRectF:
        font_metrics = QFontMetrics(self.font)
        text_rect = font_metrics.boundingRect(self.text)
        text_rect.setHeight(font_metrics.ascent())
        return text_rect

    def paint(self, painter: QPainter, option: QStyleOptionGraphicsItem, widget: QWidget = ...) -> None:
        painter.setPen(self.pen)
        painter.setFont(self.font)
        painter.scale(1, -1)
        painter.drawText(self.coor, self.text)
      
class PointDetailPanelItem(QGraphicsItem):
    """Mini panel con fondo y borde que muestra ID, valor y coordenadas de un punto específico.

    El item está anclado al punto (lo sigue en la animación); el panel se
    puede arrastrar con el ratón para ubicarlo donde no tape el modelo. Lo que
    se mueve es su desplazamiento respecto al punto, en píxeles de pantalla.
    """

    PADDING = 6
    OFFSET_X = 12   # px a la derecha del punto (posición inicial del panel)
    OFFSET_Y = -8   # px sobre el punto

    def __init__(self, node_id: str, coordinatesX: float, coordinatesY: float):
        QGraphicsItem.__init__(self)
        self.setFlag(QGraphicsItem.ItemIgnoresTransformations)
        self.setAcceptedMouseButtons(Qt.LeftButton)
        self.setCursor(Qt.OpenHandCursor)
        self.node_id_text = f'MP{node_id}'
        self.value_text = ""
        self.coord_text = ""
        self.font_size = 12
        self.offset = QPointF(self.OFFSET_X, self.OFFSET_Y)
        self.setVisible(False)
        self.setZValue(200)
        self.coordenates = QPointF(coordinatesX, coordinatesY)
        self.setPos(self.coordenates)

        self.bg_color = QColor(20, 20, 30, 215)
        self.border_pen = QPen(QColor("#4da6ff"), 1)
        self.pen_id = QPen(QColor("#88ccff"))
        self.pen_value = QPen(QColor("#ffffff"))
        self.pen_coord = QPen(QColor("#aaaaaa"))

    def setSize(self, size: int):
        self.prepareGeometryChange()
        self.font_size = size
        self.update()

    def setData(self, value: str, coord_x: float, coord_y: float):
        self.prepareGeometryChange()
        self.value_text = value
        self.coord_text = f"({coord_x:.3f}, {coord_y:.3f})"
        self.update()

    def newPos(self, pos: QPointF):
        self.coordenates = pos
        self.setPos(pos)

    def _lines(self):
        """(texto, fuente, métricas, pluma) de cada renglón del panel."""
        sz = self.font_size
        font_id = QFont("Ubuntu", sz)
        font_id.setWeight(QFont.Bold)
        font_val = QFont("Monospace", max(sz - 1, 7))
        font_coord = QFont("Ubuntu", max(sz - 2, 6))
        return [
            (self.node_id_text, font_id,    QFontMetrics(font_id),    self.pen_id),
            (self.value_text,   font_val,   QFontMetrics(font_val),   self.pen_value),
            (self.coord_text,   font_coord, QFontMetrics(font_coord), self.pen_coord),
        ]

    def _panelRect(self, lines=None) -> QRectF:
        """Rectángulo del panel; su esquina inferior izquierda está en self.offset."""
        lines = lines or self._lines()
        p = self.PADDING
        widths = [fm.horizontalAdvance(txt) for txt, _, fm, _ in lines if txt]
        panel_w = (max(widths) if widths else 80) + p * 2
        panel_h = sum(fm.height() for _, _, fm, _ in lines) + p * 2
        return QRectF(self.offset.x(), self.offset.y() - panel_h, panel_w, panel_h)

    def boundingRect(self) -> QRectF:
        # el panel, el punto indicador y la línea que los une
        return self._panelRect().united(QRectF(-5, -5, 10, 10)).adjusted(-2, -2, 2, 2)

    def shape(self) -> QPainterPath:
        # solo el panel recibe el clic; fuera de él, el clic sigue a la escena
        path = QPainterPath()
        path.addRect(self._panelRect())
        return path

    def mousePressEvent(self, event):
        self.setCursor(Qt.ClosedHandCursor)
        event.accept()

    def mouseMoveEvent(self, event):
        self.prepareGeometryChange()
        self.offset += event.pos() - event.lastPos()
        self.update()

    def mouseReleaseEvent(self, event):
        self.setCursor(Qt.OpenHandCursor)
        event.accept()

    def paint(self, painter: QPainter, option, widget):
        lines = self._lines()
        p = self.PADDING
        rect = self._panelRect(lines)
        x0, y0 = rect.x(), rect.y()

        # línea de referencia: desde el centro del punto hasta la esquina más
        # cercana del panel (el panel puede quedar a cualquier lado)
        corners = (rect.topLeft(), rect.topRight(), rect.bottomLeft(), rect.bottomRight())
        anchor = min(corners, key=lambda c: c.x() ** 2 + c.y() ** 2)
        line_pen = QPen(QColor("#4da6ff"), 1, Qt.DotLine)
        line_pen.setCapStyle(Qt.RoundCap)
        painter.setPen(line_pen)
        painter.setBrush(Qt.NoBrush)
        painter.drawLine(QPointF(0, 0), anchor)

        # punto indicador en el origen
        painter.setPen(Qt.NoPen)
        painter.setBrush(QBrush(QColor("#4da6ff")))
        painter.drawEllipse(QPointF(0, 0), 3, 3)

        # fondo y borde del panel
        painter.setPen(self.border_pen)
        painter.setBrush(QBrush(self.bg_color))
        painter.drawRoundedRect(rect, 4, 4)

        y_cur = y0 + p
        for txt, font, fm, pen in lines:
            painter.setPen(pen)
            painter.setFont(font)
            painter.drawText(QPointF(x0 + p, y_cur + fm.ascent()), txt)
            y_cur += fm.height()


class ItemResultNode(QGraphicsItem):
    """color_type 1 o 2"""
    COLOR_1A = "#e8ca7b"
    COLOR_1B = "#a8821d"

    COLOR_2A = "#a89565"
    COLOR_2B = "#594c2b"
    
    signal_time_steps_changed = Signal(int)

    def __init__(self, radius, random_color_bicolor, graphic_time, data_result, result_min, result_max, text_node: TextNoMpItem, circle_node: CircleMpItem,  arrow_node: ArrowMpItem):
        QGraphicsItem.__init__(self)
        
        # Datos del resultado
        self.times = graphic_time
        self.no_data = len(self.times)
        self.data_result = data_result
        self.coorX = data_result['CORX']
        self.coorY = data_result['CORY']
        self.result_min = result_min
        self.result_max = result_max
        # (mín, máx) fijado a mano para el color; None = el de la corrida
        self.color_range = None

        
        # texto 
        self.text_node = text_node
        self.text_node.setVisible(False)
        self.text_node.setZValue(100)
        self.showLabel = False
        

        # Circulo
        self.circle_node = circle_node
        self.circle_node.setVisible(True)
        self.circle_node.setZValue(50)
        self.showCircle = True

        # Flecha
        self.arrow_node = arrow_node
        self.arrow_node.setVisible(False)
        self.arrow_node.setZValue(90)

               
        # 
        self.type_result = 'default'
        self.axis = 'XY'
        self.vector = False
        self.percent = 0
        self.min_value = 0
        self.max_value = 0
        self.value_data = 0
        # componetes de un vector
        self.vector_draw = (0, 0)

        self.random_color_bicolor = random_color_bicolor
        self.radius = radius
        self._time_view = 0
        self.hue = 0

        # panel de detalle (asignado externamente desde model_Result)
        self._detail_panel_node: Optional['PointDetailPanelItem'] = None
        # modo "solo ID" del checkbox
        self._show_only_id = False
        # [(frame, pincel)] si el material del grupo cambia entre etapas
        self._material_timeline = []
        # flechas de la fuerza y la velocidad inicial asignadas al punto
        self._load_items = []

        xo = self.coorX[0]
        yo = self.coorY[0]        
        self.coor = QPointF(xo, yo)
        self.movePoint(self.coor)
        
        '''
        # Crear una sombra difusa
        self.shadow_effect = QGraphicsDropShadowEffect()
        self.shadow_effect.setColor(QColor("#555"))
        self.shadow_effect.setBlurRadius(25)
        self.shadow_effect.setOffset(20, 20)

        # Aplicar la sombra al item
        self.setGraphicsEffect(self.shadow_effect)
        '''

        
        
        self.gradient = QRadialGradient(self.radius / 4, self.radius / 2,
                        self.radius, self.radius / 2, self.radius / 2)
        self.pen = QPen(QColor('#55555500'), 0, Qt.SolidLine)
        #por defecto
        self.color_style = "Material"
        self.updateColorPoint()


        
        
    def regressTime(self, time_view):
        self._time_view = time_view
        self.movePoint(QPointF(self.coorX[self._time_view], self.coorY[self._time_view]))
        self.updateColorPoint()
        if self.vector:
            self.updateVector() 
        
        
    def advanceTime(self,time_view):
        self._time_view = time_view  
        self.movePoint(QPointF(self.coorX[self._time_view], self.coorY[self._time_view]))
        self.updateColorPoint()
        if self.vector:
            self.updateVector() 
        
        
    #:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::


    def setTypeResult(self, type_result, axis, vector, color_style, hue):   
        self.color_style = color_style
        self.hue = hue
        self.type_result = type_result
        self.axis = axis
        self.vector = vector
        
        # muestra o oculata la flecha
        if self.type_result in ['default', 'sig', 'epsp', 'epse'] or self.type_result in SCALAR_RESULTS:
            self.showCircle = True
        elif self.vector:
            self.showCircle = False 
            self.updateVector()        
        else:
            self.showCircle = True       

        self._applyVisibility()
        self.updateColorPoint()
    
    def setSizePoints(self, size_points):
        self.radius = size_points
        self.circle_node.setRadius(size_points)
        self.arrow_node.setArrowSize(size_points)
    
    def setSizeTexts(self, size_texts):
        self.text_node.setSize(size_texts)
        if self._detail_panel_node is not None:
            self._detail_panel_node.setSize(size_texts)

    def setShowOnlyId(self, visible: bool):
        """Checkbox 'Ver numeración': muestra solo el nº del punto, sin valor."""
        self._show_only_id = visible
        self.showLabel = visible
        if visible:
            self.text_node.setTextResult("")
        self._applyVisibility()

    def setDetailPanelNode(self, panel: 'PointDetailPanelItem'):
        self._detail_panel_node = panel

    def setMaterialTimeline(self, timeline):
        """[(frame_inicio, QBrush)]: color por material de cada etapa, para
        cuando una etapa cambia el material del grupo (CAMBIOMATERIAL)."""
        self._material_timeline = timeline
        if timeline:
            self.updateColorPoint()

    def setLoadItems(self, items):
        """Flechas de fuerza y velocidad inicial que siguen al punto."""
        self._load_items = items
        for item in items:
            item.setPos(self.coor)

    def setLoadsVisible(self, visible: bool):
        for item in self._load_items:
            if visible and not item.isVisible():
                item.setPos(self.coor)
            item.setVisible(visible)

    def setDetailPanelVisible(self, visible: bool, size_text: int = None):
        if self._detail_panel_node is None:
            return
        if size_text is not None:
            self._detail_panel_node.setSize(size_text)
        self._detail_panel_node.setVisible(visible)
        if visible:
            self._detail_panel_node.newPos(self.coor)
            self._update_detail_panel()

    def _update_detail_panel(self):
        if self._detail_panel_node is None or not self._detail_panel_node.isVisible():
            return
        x = self.data_result['CORX'][self._time_view]
        y = self.data_result['CORY'][self._time_view]
        if self.type_result != 'default':
            key = result_key(self.type_result, self.axis)
            val = self.data_result[key][self._time_view]
            value_str = str(format_number(val))
        else:
            value_str = ""
        self._detail_panel_node.setData(value_str, x, y)

    def setVisibleValue(self, visible):
        self.showLabel = visible
        self._applyVisibility()
        self._updateText()

    def _applyVisibility(self):
        """Muestra el círculo o la flecha y la etiqueta según el modo. Lo que
        estaba oculto no siguió al punto (ver movePoint): se reubica al
        mostrarlo."""
        for item, visible in ((self.text_node, self.showLabel),
                              (self.circle_node, self.showCircle),
                              (self.arrow_node, not self.showCircle)):
            if visible and not item.isVisible():
                item.newPos(self.coor)
            item.setVisible(visible)

    def updateVector(self):            
        type_result = self.type_result
        if type_result in ['despl', 'vel']:

            # asigna los valores de las componentes del vector
            if "despl" in type_result:
                vector_x = self.data_result["DESPLXX"][self._time_view]
                vector_y = self.data_result["DESPLYY"][self._time_view]
                vector_xy = self.data_result["DESPLXY"][self._time_view]

            elif "vel" in type_result:
                vector_x = self.data_result["VELXX"][self._time_view]
                vector_y = self.data_result["VELYY"][self._time_view]
                vector_xy = self.data_result["VELXY"][self._time_view]

            # definir el vector a graficar


            if self.axis == 'xx':
                vector_x = vector_x
                vector_y = 0                
            elif self.axis == 'yy':
                vector_x = 0
                vector_y = vector_y
            elif self.axis == 'xy':
                vector_x = vector_x
                vector_y = vector_y

            angle_rad = math.atan2(vector_y, vector_x)
            angle_deg = math.degrees(angle_rad)
            self.arrow_node.setAngleArrow(angle_deg)


            # Escalar la flecha
            min_value = self.result_min[f'{type_result}{self.axis}'.upper()]
            max_value = self.result_max[f'{type_result}{self.axis}'.upper()]

            max_vector = max(abs(min_value), abs(max_value))
            value = math.sqrt(vector_x**2 + vector_y**2)
            scale = max(value/max_vector, 0.05)

            self.arrow_node.setArrowValue(scale)
                    

    def updateColorPoint(self):

        if self.type_result == "default":
            if self.color_style =='Material':
                if self._material_timeline:
                    # material de la etapa del frame: el último cambio que ya empezó
                    current = self._material_timeline[0][1]
                    for start, brush in self._material_timeline:
                        if start <= self._time_view:
                            current = brush
                    self.circle_node.setColor(current)
                else:
                    self.circle_node.setColorDefault()
            else:
                self.circle_node.setColorBicolor(self.random_color_bicolor)
        else:
            type_result = result_key(self.type_result, self.axis)
            if self.color_range is not None:
                min_value, max_value = self.color_range
            else:
                min_value = self.result_min[type_result]
                max_value = self.result_max[type_result]
            value_data = self.data_result[type_result][self._time_view]  
            percent = self.evaluatePercent(value_data, (min_value, max_value))
            
            if self.color_style == "Rojo-Azul":
                hue = int((percent/100)*240)
                saturation = 255
                value = 255                
            elif self.color_style == "Azul-Rojo":
                hue = int((1-(percent/100))*240)
                saturation = 255
                value = 255                
            elif self.color_style == "Escala de grises":
                inv_percent = 100 - percent
                hue = 0
                saturation = 0
                value = int(1+((inv_percent/100)*253))
            elif self.color_style == "Escala color":
                hue = self.hue
                saturation = int(1+((percent/100)*253))
                value = 255

            if self.color_style == "Amarillo-Rojo":
                color = color_ylorrd(percent / 100)
            else:
                color = QColor.fromHsv(hue, saturation, value)
            self.brush = QBrush(color)   
            if self.showCircle:
                self.circle_node.setColor(self.brush)
            else:
                self.arrow_node.setColor(color.name())

        self._updateText()
        # actualiza el panel de detalle si está visible
        self._update_detail_panel()

    def _updateText(self):
        """Texto de la etiqueta del punto; con la etiqueta oculta no se arma
        (con miles de puntos era buena parte del costo de cada frame)."""
        if not self.showLabel:
            return
        if self._show_only_id:
            self.text_node.setTextResult("")
        elif self.type_result != 'default':
            key = result_key(self.type_result, self.axis)
            self.text_node.setTextResult(str(format_number(self.data_result[key][self._time_view])))
        else:
            x = self.data_result['CORX'][self._time_view]
            y = self.data_result['CORY'][self._time_view]
            self.text_node.setTextResult(f"({round(x,2)}, {round(y,2)})")

   
    def evaluatePercent(self, value, range):

        # Obtener los extremos del range
        min_value, max_value = sorted(range)

        # Calcular el porcentaje
        if value < min_value:
            porcentaje = 0.0
        elif value > max_value:
            porcentaje = 100.0
        else:
            range_total = max_value - min_value
            if range_total == 0:
                porcentaje = 0.0
            else:
                porcentaje = ((value - min_value) / range_total) * 100

        return porcentaje

    def getCurrentTime(self):
        return self._time_view


    def movePoint(self, pos: QPointF):
        try:
            # Solo se mueve lo que se ve; lo oculto se reubica al mostrarse
            # (_applyVisibility, setDetailPanelVisible)
            self.coor = pos
            self.setPos(pos)
            for item in (self.text_node, self.circle_node, self.arrow_node):
                if item.isVisible():
                    item.newPos(self.coor)
            for item in self._load_items:
                if item.isVisible():
                    item.setPos(self.coor)
            if self._detail_panel_node is not None and self._detail_panel_node.isVisible():
                self._detail_panel_node.newPos(self.coor)
        except Exception as e:
            print("-->Error movePoint", e)
        
    def boundingRect(self):
        return QRectF(-self.radius,-self.radius,self.radius*2,self.radius*2)

    def paint(self, painter, option, widget):
        # Nada que dibujar: el punto se ve con circle_node / arrow_node /
        # text_node. Sus visibilidades se fijan en _applyVisibility, no aquí
        # (cambiarlas al pintar forzaba otro repintado por partícula).
        pass


"""
class ItemResultBaseMeshBack(QGraphicsItem):
    COLOR_A = "#bbb"
    COLOR_B = "#666"
    COLOR_C = "#aaa"
    RADIUS = 1
    def __init__(self, x, y, width, height):
        QGraphicsItem.__init__(self)

        self.color_a = self.COLOR_A
        self.color_b = self.COLOR_B
        self.color_c = self.COLOR_C
        self.corner_radius = self.RADIUS * (width/50)

        self.x = x
        self.y = y
        self.width = width
        self.height = height

        gradient = QLinearGradient(0, 0, 0, self.height)
        gradient.setColorAt(0, QColor(self.color_a))
        gradient.setColorAt(1, QColor(self.color_b))

        # Establecer el gradiente como el fondo de la vista
        self.brush = QBrush(gradient)
        self.pen = QPen(QColor(self.color_c), 0, Qt.SolidLine)

        # Crear una sombra difusa
        self.shadow_effect = QGraphicsDropShadowEffect()
        self.shadow_effect.setColor(QColor("#999"))
        self.shadow_effect.setBlurRadius(40)
        self.shadow_effect.setOffset(3, 3)

        # Aplicar la sombra al item
        self.setGraphicsEffect(self.shadow_effect)
        self.setZValue(100) 

    def boundingRect(self):
        return QRectF(self.x - (self.width ), self.y - (self.height / 10), self.width * 3, self.height / 10)

    def paint(self, painter, option, widget):
        painter.setPen(self.pen)
        painter.setBrush(self.brush)

        # Especifica el radio de las esquinas curvas (10 en este ejemplo, pero puedes ajustarlo a tu gusto)
        
        painter.drawRoundedRect(self.boundingRect(), self.corner_radius, self.corner_radius)

"""     

class ItemResultColorBar(QGraphicsItem):
    
    RADIUS = 50
    FONTSIZE = 10
    TITLE_LEADING = 11  # separación entre renglones del título

    def __init__(self,  x , y, height_text=0.1, width = 0.8, height = 1.5):
        QGraphicsItem.__init__(self)
        
        #se puede mover
        self.setFlag(QGraphicsItem.ItemIsMovable)
        self.setFlag(QGraphicsItem.ItemSendsGeometryChanges)
        self.setZValue(-1)

        self.x = x
        self.y = y
        self.width = width*100
        self.height = height*100
        self.corner_radius = self.RADIUS * (width/50)
                
        self.rect_color_h= 100        
        self.rect_color = QRectF(self.x, self.y, self.rect_color_h/6, self.rect_color_h)   
        self.lines = [
            QLineF(self.x , self.y + (self.rect_color_h)*1, self.x + (self.rect_color_h/4), self.y+(self.rect_color_h)*1),
            QLineF(self.x , self.y + (self.rect_color_h)*0.75, self.x + (self.rect_color_h/4), self.y+(self.rect_color_h)*0.75),
            QLineF(self.x , self.y + (self.rect_color_h)*0.50, self.x + (self.rect_color_h/4), self.y+(self.rect_color_h)*0.50),
            QLineF(self.x , self.y + (self.rect_color_h)*0.25, self.x + (self.rect_color_h/4), self.y+(self.rect_color_h)*0.25),
            QLineF(self.x , self.y + (self.rect_color_h)*0.0, self.x + (self.rect_color_h/4), self.y+(self.rect_color_h)*0.0)
        ]     
        
        self.setText(1,0)       
        self.setColorType(1)
        # Establecer el gradiente como el fondo de la vista
                
        self.pen_bar1 = QPen(QColor("#555"))
        self.font_bar1 = QFont("Times", self.FONTSIZE-3, 0)
        
        self.pen = QPen(QColor("#222"))
        # título casi del tamaño de los valores, en negrita
        self.font = QFont("Times", self.FONTSIZE-2, QFont.Bold)
        self.title_lines = []
        
        self.cardColorBar()
        
    def setText(self, max, min):
        self.texts = []
        for i in range(5):
            self.texts.append({})
            number = min + (i*(max-min)/4)
            self.texts[i]['text'] = format_number(number)
            self.texts[i]['coor'] = QPointF(self.x + (self.rect_color_h/4), self.y-(self.rect_color_h)*(i/4))
            
        
    def setTypeResult(self, type_result, axis, max, min):
        # Título en dos renglones: nombre arriba; eje y unidad abajo, para que
        # la tarjeta no crezca a lo ancho
        self.prepareGeometryChange()
        self.title_lines = colorbar_title(type_result, axis)
        self.setText(max, min)
        self.update()
        
    def setScaleView(self, scale):
        self.setScale(scale)
        self.width = self.width*scale
        self.height = self.height*scale
       
    def setColorType(self, color_type, color=QColor("#2d2df2")):
        gradient = QLinearGradient(0,0,0,self.rect_color_h)
        

        if  color_type == 1: # Rojo-Azul
            gradient.setColorAt(0.0, QColor(255, 0, 0, 255)) # rojo
            gradient.setColorAt(0.25, QColor(255, 255, 0, 255)) # amarillo
            gradient.setColorAt(0.5, QColor(0, 255, 0, 255)) # verde            
            gradient.setColorAt(0.75, QColor(0, 255, 255, 255)) # cyan
            gradient.setColorAt(1.0, QColor(0, 0, 255, 255)) # azul
                       
        elif color_type == 2: # Escala de grises
            gradient.setColorAt(0, QColor(255, 255, 255, 255))
            gradient.setColorAt(1, QColor(0, 0, 0, 255)) # 
        
        elif color_type == 3: # Escala color
            gradient.setColorAt(0, QColor(255, 255, 255, 255))
            gradient.setColorAt(1, color)

        elif  color_type == 4: # Azul-Rojo       
            gradient.setColorAt(0.0, QColor(0, 0, 255, 255)) # azul
            gradient.setColorAt(0.25, QColor(0, 255, 255, 255)) # cyan
            gradient.setColorAt(0.5, QColor(0, 255, 0, 255)) # verde            
            gradient.setColorAt(0.75, QColor(255, 255, 0, 255)) # amarillo
            gradient.setColorAt(1.0, QColor(255, 0, 0, 255)) # rojo

        elif color_type == 5: # Amarillo-Rojo
            for position, rgb in YLORRD:
                gradient.setColorAt(position, QColor(*rgb))

        self.brush_rect_color = QBrush(gradient)
        self.pen_rect_color = QPen(QColor("#555"), 0, Qt.SolidLine)
        
        #update
        self.update()
                    
    def cardColorBar(self):
        
        # Establecer el gradiente como el fondo de la vista
        self.brush_background = QBrush(QColor("#fafafa"))
        self.pen_background = QPen(QColor("#aaa"), 0, Qt.SolidLine)
        
        # Crear una sombra difusa
        self.shadow_effect = QGraphicsDropShadowEffect()
        self.shadow_effect.setColor(QColor("#aaa"))
        self.shadow_effect.setBlurRadius(20)
        self.shadow_effect.setOffset(3, 3)

        # Aplicar la sombra al item
        self.setGraphicsEffect(self.shadow_effect)
        self.setZValue(100) 
        
    def boundingRect(self):
        margin = self.width / 10
        fm = QFontMetricsF(self.font)
        title = max((fm.horizontalAdvance(t) for t in self.title_lines), default=0) + 2 * margin
        extra = self.TITLE_LEADING * max(len(self.title_lines) - 1, 0)
        return QRectF(self.x - margin, self.y-(self.height/20), max(self.width, title), self.height + extra)

    def paint(self, painter, option, widget):
        
        painter.setPen(self.pen_background)
        painter.setBrush(self.brush_background)

        # Especifica el radio de las esquinas curvas (10 en este ejemplo, pero puedes ajustarlo a tu gusto)
        
        painter.drawRoundedRect(self.boundingRect(), 3, 3)
        painter.drawRect
        
        painter.setPen(self.pen_rect_color)
        painter.setBrush(self.brush_rect_color)
        painter.drawRect(self.rect_color)
        
        
        for line in self.lines:
            painter.drawLine(line)
        
        painter.scale(1, -1)
        painter.setPen(self.pen_bar1)
        painter.setFont(self.font_bar1)
        
        for text in self.texts:
            painter.drawText(text['coor'], text['text'])
        
        painter.setPen(self.pen)
        painter.setFont(self.font)
        # el último renglón queda donde estaba el título; los demás, encima
        n = len(self.title_lines)
        for i, line in enumerate(self.title_lines):
            painter.drawText(QPointF(self.x, self.y - 120 - self.TITLE_LEADING * (n - 1 - i)), line)
              
class ItemResultAxisMeshBack(QGraphicsItem):

    WIDTH = 0.05
    COLOR = "#222222"


    def __init__(self, x, y, width, height ):
        QGraphicsItem.__init__(self)

        self.color = self.COLOR
        # Grosor según la dimensión que manda al ajustar el modelo a la vista
        # (ver ItemResultLabelGridMeshBack)
        self.width_border = self.WIDTH*(max(width, 1.5*height)/50)

        self.x = x
        self.y = y
        self.width = width
        self.height = height

        
        self.path = QPainterPath()
        points = [] 
        points.append(QPointF(x, y))
        points.append(QPointF(x + width, y))
        points.append(QPointF(x + width,y + height))
        points.append(QPointF(x, y + height))
        points.append(QPointF(x,y))

        self.path.addPolygon(QPolygonF(points))

   
        
        self.pen = QPen(QColor( self.color), self.width_border, Qt.SolidLine)
        #self.pen.setCosmetic(True)
        #self.pen.setWidthF(1.5)
   

    def boundingRect(self):
        return QRectF(self.x ,self.y ,self.width ,self.height )



    def paint(self, painter, option, widget):
        
        painter.setPen(self.pen)            
        painter.drawRect(self.boundingRect())

class ItemResultGridMeshBack(QGraphicsItem):

    WIDTH = 0
    COLOR = "#aaa"


    def __init__(self, x, y, width, height,
                 nodes, elements):
        QGraphicsItem.__init__(self)

        self.color = self.COLOR
        self.width_border = self.WIDTH

        self.x = x
        self.y = y
        self.width = width
        self.height = height
        len_min = min(self.width, self.height)
        dxy = len_min/10
        no_lines_x = math.ceil(self.width / dxy)
        no_lines_y = math.ceil(self.height / dxy)
        
        
        self.lines = []

        for i in range(no_lines_x):
            x1=x + (i*dxy)
            x2=x + (i*dxy)
            y1=y
            y2=y+height
            line = QLineF(x1,y1,x2,y2)
            self.lines.append(line)

        for i in range(no_lines_y):
            x1=x 
            x2=x + width
            y1=y + (i*dxy)
            y2=y + (i*dxy)
            line = QLineF(x1,y1,x2,y2)
            self.lines.append(line)
        
        self.elements = []

        for id_element in elements:
            element = elements[id_element]  
            p1 = QPointF(
                nodes[element[0]]['COORDINATES'][0],
                nodes[element[0]]['COORDINATES'][1]
                )
            p2 = QPointF(nodes[element[1]]['COORDINATES'][0], nodes[element[1]]['COORDINATES'][1])
            p3 = QPointF(nodes[element[2]]['COORDINATES'][0], nodes[element[2]]['COORDINATES'][1])
            p4 = QPointF(nodes[element[3]]['COORDINATES'][0], nodes[element[3]]['COORDINATES'][1])
            rectang = QRectF(p1, p3)
            self.elements.append(rectang)


   
        
        self.pen = QPen(QColor( self.color), self.width_border, Qt.SolidLine)
        #self.pen.setCosmetic(True)
        #self.pen.setWidthF(1.5)
   

    def boundingRect(self):
        return QRectF(self.x ,self.y ,self.width ,self.height )


    def paint(self, painter, option, widget):
        
        painter.setPen(self.pen)            
        #painter.drawLines(self.lines)
        painter.drawRects(self.elements)
        
class ItemResultLabelGridMeshBack(QGraphicsItem):

    WIDTH = 0.2
    COLOR = "#888"


    def __init__(self, scene, x, y, width, height, 
                nodes,
                nodes_boundary_top,
                nodes_boundary_bottom, 
                nodes_boundary_left, 
                nodes_boundary_right  ):
        QGraphicsItem.__init__(self)
        
        self.nodes = nodes 

        self.color = self.COLOR
        # Tamaños referidos a la dimensión que manda al ajustar el modelo a la
        # vista (más ancha que alta, ≈ 3:2): así las etiquetas se ven del mismo
        # tamaño en pantalla en cualquier modelo. Con min(ancho, alto) una
        # columna angosta (consolidación 1D) dejaba etiquetas y marcas diminutas.
        # Los divisores dan lo mismo que antes en un modelo de 60 x 32 m (talud).
        len_ref = max(width, 1.5*height)
        self.width_border = self.WIDTH *(len_ref/50)

        self.x = x
        self.y = y
        self.width = width
        self.height = height
        line_label_dxy = len_ref/188
        text_height = len_ref/940
        
        self.labes_text = []
        self.lines = []
        
        num_labels = min(10, len(nodes_boundary_top))
        step = len(nodes_boundary_top) // num_labels

        for i in range(0, len(nodes_boundary_top), step):
            top = nodes_boundary_top[i]
            xi = nodes[top]['COORDINATES'][0]
            yi = nodes[top]['COORDINATES'][1]
            p1 = QPointF(xi, yi)
            p2 = QPointF(xi, yi + (line_label_dxy * 1.5))
            line = QLineF(p1, p2)
            self.lines.append(line)
            
            text_label = ItemResultTextLabel(text=f"{xi:.2f}",
                                            coordinatesX=xi,
                                            coordinatesY=yi,
                                            angle_degrees=0,
                                            alignment='TOP')
            text_label.setScale(text_height)
            scene.addItem(text_label)
            self.labes_text.append(text_label)
            
        # For nodes_boundary_bottom
        num_labels = min(10, len(nodes_boundary_bottom))
        step = len(nodes_boundary_bottom) // num_labels

        for i in range(0, len(nodes_boundary_bottom), step):
            bottom = nodes_boundary_bottom[i]
            xi = nodes[bottom]['COORDINATES'][0]
            yi = nodes[bottom]['COORDINATES'][1]
            p1 = QPointF(xi, yi)
            p2 = QPointF(xi, yi - (line_label_dxy * 1.5))
            line = QLineF(p1, p2)
            self.lines.append(line)
            
            text_label = ItemResultTextLabel(text=f"{xi:.2f}",
                                            coordinatesX=xi,
                                            coordinatesY=yi,
                                            angle_degrees=0,
                                            alignment='BOTTOM')
            text_label.setScale(text_height)
            scene.addItem(text_label)
            self.labes_text.append(text_label)

        # For nodes_boundary_left
        num_labels = min(10, len(nodes_boundary_left))
        step = len(nodes_boundary_left) // num_labels

        for i in range(0, len(nodes_boundary_left), step):
            left = nodes_boundary_left[i]
            xi = nodes[left]['COORDINATES'][0]
            yi = nodes[left]['COORDINATES'][1]
            p1 = QPointF(xi, yi)
            p2 = QPointF(xi - (line_label_dxy * 1.5), yi)
            line = QLineF(p1, p2)
            self.lines.append(line)
            
            text_label = ItemResultTextLabel(text=f"{yi:.2f}",
                                            coordinatesX=xi,
                                            coordinatesY=yi,
                                            angle_degrees=0,
                                            alignment='LEFT')
            text_label.setScale(text_height)
            scene.addItem(text_label)
            self.labes_text.append(text_label)

        # For nodes_boundary_right
        num_labels = min(10, len(nodes_boundary_right))
        step = len(nodes_boundary_right) // num_labels

        for i in range(0, len(nodes_boundary_right), step):
            right = nodes_boundary_right[i]
            xi = nodes[right]['COORDINATES'][0]
            yi = nodes[right]['COORDINATES'][1]
            p1 = QPointF(xi, yi)
            p2 = QPointF(xi + (line_label_dxy * 1.5), yi)
            line = QLineF(p1, p2)
            self.lines.append(line)
                
            text_label = ItemResultTextLabel(text=f"{yi:.2f}",
                                            coordinatesX=xi,
                                            coordinatesY=yi,
                                            angle_degrees=0,
                                            alignment='RIGHT')
            text_label.setScale(text_height)
            scene.addItem(text_label)
            self.labes_text.append(text_label)
              
                
        self.pen = QPen(QColor( self.color), self.width_border, Qt.SolidLine)
        #self.pen.setCosmetic(True)
        #self.pen.setWidthF(1.5)
   

    def boundingRect(self):
        return QRectF(self.x ,self.y ,self.width ,self.height )


    def paint(self, painter, option, widget):
        
        painter.setPen(self.pen)            
        painter.drawLines(self.lines)
    
    #reimplemetar setVisible
    def setVisible(self, visible: bool):      
        for labe_text in self.labes_text:
            labe_text.setVisible(visible) 
        QGraphicsItem.setVisible(self, visible)
        for child in self.childItems():
            child.setVisible(visible)
        '''
        '''

class ItemResultTextLabel(QGraphicsItem):
    """ alignment >> TOP, BOTTOM, LEFT, RIGHT"""

    COLOR = "#222"
    FONT_SIZE = 10

    def __init__(self, text: str, coordinatesX, coordinatesY, angle_degrees=0, alignment="RIGHT"):
        QGraphicsItem.__init__(self)

        self.color = self.COLOR
        self.angle_degrees = angle_degrees        
        self.text = "{}".format(text)      
        self.position = QPointF(coordinatesX, coordinatesY)
        self.newPos(self.position)
        self.pen = QPen(QColor(self.color))

        self.font = QFont("Times", self.FONT_SIZE)

        font_metrics = QFontMetrics(self.font)
        width = font_metrics.boundingRect(self.text).width()
        height = font_metrics.ascent()
        self.coor = QPointF(0, 0)
        if alignment=="TOP":
            self.coor = QPointF(-width/2, -height)
        elif alignment=="BOTTOM":
            self.coor = QPointF(-width/2,  (height*2))
        elif alignment=="LEFT":
            self.coor = QPointF((-width*2), height/2)
        elif alignment=="RIGHT":
            self.coor = QPointF(width,  height/2)
        # Área real del texto en coordenadas del ítem: paint() invierte el eje y
        # y escribe con la línea base en coor. (QFontMetrics.boundingRect(texto)
        # no sirve aquí: su origen puede salir muy lejos, p. ej. en 100000, y
        # con eso el ajuste de la vista dejaba el modelo diminuto en una esquina.)
        self._rect = QRectF(self.coor.x(), -self.coor.y() - font_metrics.descent(),
                            width, height + font_metrics.descent())

    def newPos(self, pos:QPointF|QPoint):
        self.position = pos
        self.setPos(pos)

    def boundingRect(self) -> QRectF:
        return self._rect

    def paint(self, painter: QPainter, option, widget=None):
        painter.setPen(self.pen)
        painter.setFont(self.font)
        painter.scale(1, -1)

        painter.drawText(self.coor, self.text)


