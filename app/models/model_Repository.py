
from PySide6.QtCore import (QFile)
import json
import os

class ModelRepository():
    """
    Clase que representa un repositorio que interactua con la base de datos del proyecto actual.

    Args:
        path_project_current (str): Ruta del proyecto actual.

    Attributes:
        __path_db_project (str): Ruta de la base de datos del proyecto.
        __original_copy_db_project (dict): Copia original de la base de datos del proyecto.
        __unguarded_copy_db_project (dict): Copia no protegida de la base de datos del proyecto.
        __name_doc_py (str): Nombre del archivo del documento.

    """
    def __init__(self, path_project_current) -> None:
        super().__init__()

        self.__path_db_project = path_project_current
        self.__original_copy_db_project = None
        self.__unguarded_copy_db_project = None
        self.__name_doc_py = os.path.basename(__file__) 


        #inicializa las copias de la base de datos del proyecto
        self.__initDb()


    ###############################################################################
	# ::::::::::::::::::::         MÉTODOS CONFIGURAR        ::::::::::::::::::::
	###############################################################################
    def __initDb(self):
        """
        Realiza una copia original de la base de datos del proyecto y otra original.

        """

        BD = self.__path_db_project
        if QFile.exists(BD):            
            with open(BD, 'r', encoding='utf-8') as a: 
                self.__original_copy_db_project = json.load(a)
                a.close()

            with open(BD, 'r', encoding='utf-8') as b: 
                self.__unguarded_copy_db_project = json.load(b)
                b.close()
        else:            
            print("[Doc: {}] No se encontró la base de datos de {}".format(self.__name_doc_py,BD))   
    
    # C R U D
    # CREATE: crear/agregar registro 
    # READ: leer registro 
    # UPDATE: actualizar registro
    # DELETE: eliminar registro 

   
    ###############################################################################
	# ::::::::::::::::::::        MÉTODOS DB INFORMACION       ::::::::::::::::::::
	###############################################################################   
    def readInformationDB(self): 
        """
        Lee la información básica almacenada en la base de datos del proyecto actual.

        Returns:
            dict: Diccionario con la información básica almacenada en la base de datos.
        """

        return self.__unguarded_copy_db_project['INFORMACION']
    
    def updateInformationDB(self, name_project=None, location=None,
                                 author=None,  description=None):
        """
        Actualiza la información la básica almacenada en la base de datos del proyecto actual.

        Args:
            name_project (str): Nombre del proyecto. (default= None)
            location (str): Localización del proyecto. (default= None)
            author (str): Autor del proyecto. (default= None)
            description (str): Descripción del proyecto. (default= None)

        Returns:
            bool: True si la actualización fue exitosa, False en caso contrario.

        """
        try:  
            if name_project != None:          
                self.__unguarded_copy_db_project['INFORMACION']['NOMBREPROYECTO']=name_project
            if location != None:          
                self.__unguarded_copy_db_project['INFORMACION']['LOCALIZACION']=location
            if author != None:        
                self.__unguarded_copy_db_project['INFORMACION']['AUTOR']=author
            if description != None:          
                self.__unguarded_copy_db_project['INFORMACION']['DESCRIPCION']=description
            
            return True
      
        except BaseException as err:
            print("[Doc: {}] Error al actualizar registro en <INFORMACION> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False 

    ###############################################################################
	# ::::::::::::::::::::      MÉTODOS DB CONFIGURACION       ::::::::::::::::::::
	###############################################################################   
    def readConfigDB(self):
        """
        Lee la configuración básica almacenada en la base de datos del proyecto actual.

        Returns:
            dict: Diccionario con la configuración básica almacenada en la base de datos.
        """
        return self.__unguarded_copy_db_project['CONFIGURACION']
    
    def updateConfigDB(self, gravity = None):
        """Actualiza la configuración básica almacenada en la base de datos del proyecto actual.

        Args:
            gravity(float): Valor de la gravedad para el proyecto (default= None).

        Returns:
            bool: True si la actualización fue exitosa, False en caso contrario.

        """

        try:
            if gravity != None:
                self.__unguarded_copy_db_project['CONFIGURACION']['GRAVEDAD']=gravity

            return True

        except BaseException as err:
            print("[Doc: {}]  Error al actualizar registro en <CONFIGURACION> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False

    ###############################################################################
	# ::::::::::::::::::::        MÉTODOS DB ITEMSDIBUJO       ::::::::::::::::::::
	###############################################################################   
    
	# ::::::::::::::::::::        PUNTOS       ::::::::::::::::::::
    def createItemPointDrawDB(self, id_point, name, coordinates):
        try:           
            self.__unguarded_copy_db_project['ITEMSDIBUJO']['PUNTOS'][id_point] = {
            "NAME": name,
            "COORDINATES": coordinates
            }  
            
            return True
        except BaseException as err:
            print("[Doc: {}] Error al agregar registro en <ITEMSDIBUJO> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False
                
    def readItemPointDrawDB(self):
        """
        Lee los items de dibujo (puntos) almacenados en la base de datos del proyecto actual.
        Returns:
            (dict): Diccionario con los items de dibujo (puntos) del proyecto.
        """

        return self.__unguarded_copy_db_project['ITEMSDIBUJO']['PUNTOS']
    
    def updateItemPointDrawDB(self, id_point, name=None, coordinates=None):
        """Actualiza los items de dibujo (puntos) almacenados en la base de datos del proyecto actual.

        Args:
            
            id_point (str): id del item/punto. (default= None)
            name (str): nombre del item/punto. (default= None)
            coordinates (list): coordenadas del item/punto. (default= None)

        Returns:
            bool: True si la actualización fue exitosa, False en caso contrario.

        """ 
        try:  
            if  id_point in self.__unguarded_copy_db_project['ITEMSDIBUJO']['PUNTOS']:
                if name != None:          
                    self.__unguarded_copy_db_project['ITEMSDIBUJO']['PUNTOS'][id_point]["NAME"]=name
                if coordinates != None:          
                    self.__unguarded_copy_db_project['ITEMSDIBUJO']['PUNTOS'][id_point]["COORDINATES"]=coordinates
            return True
        except BaseException as err:
            print("[Doc: {}] Error al actualizar registro en <ITEMSDIBUJO> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False
        
    def deleteItemPointDrawDB(self, id_point):
        """elimina el item de dibujo (puntos) de la copia sin guardar de la db del proyecto.
        Args:
            id_item_point (dic): id del item a eliminar.
        Returns:
            (bool): 
                : True >> si se agrega correctamente los items al proyecto
                : False >> si no se encontró la db del proyecto.
        """ 
        try:  
            if  id_point in self.__unguarded_copy_db_project['ITEMSDIBUJO']['PUNTOS']:
                del self.__unguarded_copy_db_project['ITEMSDIBUJO']['PUNTOS'][id_point]
           
            return True
        except BaseException as err:
            print("[Doc: {}] Error al eliminar registro en <ITEMSDIBUJO> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False
    
    # ::::::::::::::::::::        LINEAS       ::::::::::::::::::::
    def createItemLineDrawDB(self, id_line, name, id_start_point, id_end_point):
        try:         
            self.__unguarded_copy_db_project['ITEMSDIBUJO']['LINEAS'][id_line] = {
            "NAME": name,
            "STARTPOINT": id_start_point,
            "ENDPOINT": id_end_point
            }  
            return True
        except BaseException as err:
            print("[Doc: {}] Error al agregar registro en <ITEMSDIBUJO> de la base de datos".format(self.__name_doc_py))            
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False
    
    def readItemLineDrawDB(self):

        """
        Lee los items de dibujo (lineas) almacenados en la base de datos del proyecto actual.
        Returns:
            (dict): Diccionario con los items de dibujo (lineas) del proyecto.
        """
        return self.__unguarded_copy_db_project['ITEMSDIBUJO']['LINEAS']
    
    def updateItemLineDrawDB(self, id_line, name=None, id_start_point=None, id_end_point=None):


        try:  
            if  id_line in self.__unguarded_copy_db_project['ITEMSDIBUJO']['LINEAS']:
                if name != None:          
                    self.__unguarded_copy_db_project['ITEMSDIBUJO']['LINEAS'][id_line]["NAME"]=name
                if id_start_point != None:          
                    self.__unguarded_copy_db_project['ITEMSDIBUJO']['LINEAS'][id_line]["STARTPOINT"]=id_start_point
                if id_end_point != None:          
                    self.__unguarded_copy_db_project['ITEMSDIBUJO']['LINEAS'][id_line]["ENDPOINT"]=id_end_point
            return True
        except BaseException as err:
            print("[Doc: {}] Error al actualizar registro en <ITEMSDIBUJO> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False
    
    def deleteItemLineDrawDB(self, id_line):
        try:  
   
            if  id_line in self.__unguarded_copy_db_project['ITEMSDIBUJO']['LINEAS']:
                del self.__unguarded_copy_db_project['ITEMSDIBUJO']['LINEAS'][id_line]
            
            return True
        except BaseException as err:
            print("[Doc: {}] Error al eliminar registro en <ITEMSDIBUJO> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False

    ###############################################################################
	# ::::::::::::::::::::        MÉTODOS DB MALLA       ::::::::::::::::::::
	############################################################################### 
    # ::::::::::::::::::::        MALLA DE FONDO       ::::::::::::::::::::
    
    def readMeshBackDB(self):
        """
        Lee la malla de fondo almacenadas en la base de datos del proyecto actual.
        Returns:
            (dict): Diccionario con la malla de fondo del proyecto.
        """   
        return self.__unguarded_copy_db_project['MESH']['MESHBACK']
  
    def updateMeshBackDB(self, size_dx=None, size_dy=None, size_element=None,nodes=None,elements=None,            
            nodes_boundary_top = None,nodes_boundary_bottom = None,nodes_boundary_left = None,nodes_boundary_right = None):

        try:                  
            
            if size_dx != None:   
                self.__unguarded_copy_db_project['MESH']['MESHBACK']["SIZEDX"]=size_dx
            if size_dy != None:   
                self.__unguarded_copy_db_project['MESH']['MESHBACK']["SIZEDY"]=size_dy
            if size_element != None:   
                self.__unguarded_copy_db_project['MESH']['MESHBACK']["SIZEELEMENT"]=size_element
            if nodes != None:   
                self.__unguarded_copy_db_project['MESH']['MESHBACK']["NODES"]=nodes
            if elements != None:   
                self.__unguarded_copy_db_project['MESH']['MESHBACK']["ELEMENTS"]=elements
            if nodes_boundary_top != None:   
                self.__unguarded_copy_db_project['MESH']['MESHBACK']["NODESBOUNDARYTOP"]=nodes_boundary_top
            if nodes_boundary_bottom != None:   
                self.__unguarded_copy_db_project['MESH']['MESHBACK']["NODESBOUNDARYBOTTOM"]=nodes_boundary_bottom
            if nodes_boundary_left != None:   
                self.__unguarded_copy_db_project['MESH']['MESHBACK']["NODESBOUNDARYLEFT"]=nodes_boundary_left
            if nodes_boundary_right != None:   
                self.__unguarded_copy_db_project['MESH']['MESHBACK']["NODESBOUNDARYRIGHT"]=nodes_boundary_right


            return True
        except BaseException as err:
            print("[Doc: {}] Error al actualizar registro en <MALLAS> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False    
    
    # ::::::::::::::::::::        TRIANGULARES       ::::::::::::::::::::
    def createMeshTriangularDB(self, id_Mesh, name, color, nodes, elements):
         
  
        self.__unguarded_copy_db_project['MESH']['TRIANGULARES'][id_Mesh] = {
            "NAME": name,
            "COLOR": color,
            "NODES": nodes,
            "ELEMENTS":elements
        }         

        return True
    
    def readMeshTriangularDB(self):
        """
        Lee las mallas (triangulares) almacenadas en la base de datos del proyecto actual.
        Returns:
            (dict): Diccionario con las mallas (triangulares) del proyecto.
        """   
        return self.__unguarded_copy_db_project['MESH']['TRIANGULARES']
    
    def updateMeshTriangularDB(self,id_Mesh, name=None, color=None, nodes=None, elements=None):
        try:                  
            if id_Mesh in self.__unguarded_copy_db_project['MESH']['TRIANGULARES']:
                if name != None:   
                    self.__unguarded_copy_db_project['MESH']['TRIANGULARES'][id_Mesh]["NAME"]=name
                if color != None:   
                    self.__unguarded_copy_db_project['MESH']['TRIANGULARES'][id_Mesh]["COLOR"]=color
                if nodes != None:   
                    self.__unguarded_copy_db_project['MESH']['TRIANGULARES'][id_Mesh]["NODES"]=nodes
                if elements != None:   
                    self.__unguarded_copy_db_project['MESH']['TRIANGULARES'][id_Mesh]["ELEMENTS"]=elements
            return True
        except BaseException as err:
            print("[Doc: {}] Error al actualizar registro en <MALLAS> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False    
    
    def deleteMeshTriangularDB(self, id_Mesh):
        """Elimina la malla en la copia sin guardar de la db del proyecto.

        Args:
            name (str): Nombre de la malla a eliminar (default= None).

        Returns:
            (bool): 
                : True >> si se agrega correctamente la malla al proyecto
                : False >> si no se encontró la db del proyecto.

        """         
 
        try:  

            if id_Mesh in self.__unguarded_copy_db_project['MESH']['TRIANGULARES']:
                del self.__unguarded_copy_db_project['MESH']['TRIANGULARES'][id_Mesh]            
            return True
        except BaseException as err:
            print("[Doc: {}] Error al eliminar registro en <MALLAS> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False   
   
    # ::::::::::::::::::::        CUADRILATEROS       ::::::::::::::::::::
    def createMeshQuadrilateralDB(self, id_Mesh,  name, color, nodes, elements):
        try:  

            self.__unguarded_copy_db_project['MESH']['CUADRILATEROS'][id_Mesh] = {
                "NAME": name,
                "COLOR": color,
                "NODES": nodes,
                "ELEMENTS":elements
            }
            
            return True
        except BaseException as err:
            print("[Doc: {}] Error al agregar registro en <MALLAS> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False    
    
    def readMeshQuadrilateralDB(self):
        """
        Lee las mallas (rectangulares) almacenadas en la base de datos del proyecto actual.
        Returns:
            (dict): Diccionario con las mallas (rectangulares) del proyecto.
        """    
        return self.__unguarded_copy_db_project['MESH']['CUADRILATEROS']
    
    def updateMeshQuadrilateralDB(self,id_Mesh, name=None, color=None, nodes=None, elements=None):
        """
        triangle_type:
            TRIANGULARES
            CUADRILATEROS
        """
        try:  
            if id_Mesh in self.__unguarded_copy_db_project['MESH']['CUADRILATEROS']:
                if name != None:   
                    self.__unguarded_copy_db_project['MESH']['CUADRILATEROS'][id_Mesh]["NAME"]=name
                if color != None:   
                    self.__unguarded_copy_db_project['MESH']['CUADRILATEROS'][id_Mesh]["COLOR"]=color
                if nodes != None:   
                    self.__unguarded_copy_db_project['MESH']['CUADRILATEROS'][id_Mesh]["NODES"]=nodes
                if elements != None:   
                    self.__unguarded_copy_db_project['MESH']['CUADRILATEROS'][id_Mesh]["ELEMENTS"]=elements
            return True
        except BaseException as err:
            print("[Doc: {}] Error al actualizar registro en <MALLAS> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False    
    
    def deleteMeshQuadrilateralDB(self, id_Mesh):
        """Elimina la malla en la copia sin guardar de la db del proyecto.

        Args:
            name (str): Nombre de la malla a eliminar (default= None).

        Returns:
            (bool): 
                : True >> si se agrega correctamente la malla al proyecto
                : False >> si no se encontró la db del proyecto.

        """ 

        try:  

            if id_Mesh in self.__unguarded_copy_db_project['MESH']['CUADRILATEROS']:
                del self.__unguarded_copy_db_project['MESH']['CUADRILATEROS'][id_Mesh]
            return True
        except BaseException as err:
            print("[Doc: {}] Error al eliminar registro en <MALLAS> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False    
        
    ################################################################################
	# ::::::::::::::::::::       MÉTODOS DB PROPIEDADES     ::::::::::::::::::::   
    ###############################################################################
    
    def createPropertiesDB(self, id_properties, name, color, modulus_elasticity, poisson_ratio, cohesion, friction_angle, density,  angle_dilatancy,
                           model="MOHR_COULOMB", two_phase=None):

        try:
            material = self.__unguarded_copy_db_project['MATERIALES'][id_properties] = {
                "COLOR": color,
                "NAME": name,
                "MODULOELASTICIDAD": modulus_elasticity,        #E KPa
                "RELACIONPOISSON": poisson_ratio,               #v -/-
                "COHESION": cohesion,                           #C' KPa
                "ANGULOFRICCION": friction_angle,               #Phi °
                "DENSIDAD": density,                            #P kg/m3
                "ANGULODILATANCIA": angle_dilatancy,            #Psi °
                "MODELO": model                                 #MOHR_COULOMB | ELASTICO
            }
            # Doble fase: POROSIDAD (-), PERMEABILIDAD (m/s), MODULOAGUA (kPa)
            if two_phase:
                material.update(two_phase)

            return True
        
        except BaseException as err:
            print("[Doc: {}] Error al agregar registro en <MATERIALES> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False    
       
    def readPropertiesDB(self):
        """
        Lee los puntos materiales almacenados en la base de datos del proyecto actual.
        Returns:
            (dict): Diccionario con los puntos materiales del proyecto.
        """ 
        return self.__unguarded_copy_db_project['MATERIALES']
    
    def updatePropertiesDB(self,id_properties, 
                           name=None, 
                           color=None, 
                           modulus_elasticity=None,
                           poisson_ratio=None,
                           cohesion=None,
                           friction_angle=None,
                           density=None,
                           angle_dilatancy=None,
                           model=None,
                           two_phase=None):

        try:
            if id_properties in self.__unguarded_copy_db_project['MATERIALES']: 
                if name != None:                      
                    self.__unguarded_copy_db_project['MATERIALES'][id_properties]["NAME"]=name
                if color != None:
                    self.__unguarded_copy_db_project['MATERIALES'][id_properties]["COLOR"]=color
                if modulus_elasticity != None:   
                    self.__unguarded_copy_db_project['MATERIALES'][id_properties]["MODULOELASTICIDAD"]=modulus_elasticity
                if poisson_ratio != None:   
                    self.__unguarded_copy_db_project['MATERIALES'][id_properties]["RELACIONPOISSON"]=poisson_ratio
                if cohesion != None:   
                    self.__unguarded_copy_db_project['MATERIALES'][id_properties]["COHESION"]=cohesion
                if friction_angle != None:   
                    self.__unguarded_copy_db_project['MATERIALES'][id_properties]["ANGULOFRICCION"]=friction_angle
                if density != None:
                    self.__unguarded_copy_db_project['MATERIALES'][id_properties]["DENSIDAD"]=density                    
                if angle_dilatancy != None:
                    self.__unguarded_copy_db_project['MATERIALES'][id_properties]["ANGULODILATANCIA"]=angle_dilatancy
                if model != None:
                    self.__unguarded_copy_db_project['MATERIALES'][id_properties]["MODELO"]=model
                if two_phase:
                    self.__unguarded_copy_db_project['MATERIALES'][id_properties].update(two_phase)

            return True
        except BaseException as err:
            print("[Doc: {}] Error al actualizar registro en <MATERIALES> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False    
    
    def deletePropertiesDB(self, id_properties):

        try:            
            if id_properties in self.__unguarded_copy_db_project['MATERIALES']:
                del self.__unguarded_copy_db_project['MATERIALES'][id_properties]             
            return True
        except BaseException as err:
            print("[Doc: {}] Error al eliminar registro en <MATERIALES> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False   
        
    ###############################################################################
	# ::::::::::::::::::::       MÉTODOS DB PUNTO MATERIAL     ::::::::::::::::::::
    ###############################################################################
           
    def createMaterialPointDB(self, id_MP, name,  points,
                              id_property, id_mesh_base):    
        
                
        self.__unguarded_copy_db_project['PUNTOSMATERIAL'][id_MP] = {
            "NAME": name,
            "POINTS": points,
            "IDPROPIEDAD": id_property,
            "IDMALLABASE": id_mesh_base            
        }        
        return True
    
    def readMaterialPointDB(self):
        """
        Lee los puntos materiales almacenados en la base de datos del proyecto actual.
        Returns:
            (dict): Diccionario con los puntos materiales del proyecto.
        """ 
        return self.__unguarded_copy_db_project['PUNTOSMATERIAL']
    
    def updateMaterialPointDB(self,id_MP, name=None, points=None,
                              id_property=None, id_mesh_base=None, body=None):

        try: 
            if id_MP in self.__unguarded_copy_db_project['PUNTOSMATERIAL']: 
                if name != None:                      
                    self.__unguarded_copy_db_project['PUNTOSMATERIAL'][id_MP]["NAME"]=name               
                if points != None:   
                    self.__unguarded_copy_db_project['PUNTOSMATERIAL'][id_MP]["POINTS"]=points
                if id_property != None:   
                    self.__unguarded_copy_db_project['PUNTOSMATERIAL'][id_MP]["IDPROPIEDAD"]=id_property
                if id_mesh_base != None:
                    self.__unguarded_copy_db_project['PUNTOSMATERIAL'][id_MP]["IDMALLABASE"]=id_mesh_base
                if body != None:
                    # CUERPO vacío = el grupo es su propio cuerpo (no se guarda la clave)
                    group = self.__unguarded_copy_db_project['PUNTOSMATERIAL'][id_MP]
                    if body.strip():
                        group["CUERPO"] = body.strip()
                    else:
                        group.pop("CUERPO", None)

            return True
        except BaseException as err:
            print("[Doc: {}] Error al actualizar registro en <PUNTOSMATERIAL> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False    
    
    def deleteMaterialPointDB(self, id_MP):

        try:            
            if id_MP in self.__unguarded_copy_db_project['PUNTOSMATERIAL']:
                del self.__unguarded_copy_db_project['PUNTOSMATERIAL'][id_MP]             
            return True
        except BaseException as err:
            print("[Doc: {}] Error al eliminar registro en <PUNTOSMATERIAL> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False 
        
    def updateVectorQuantityPointsMaterialDB(self, id_MP, id_node, vox=None, voy=None, fx=None, fy=None):
        try: 
            if id_MP in self.__unguarded_copy_db_project['PUNTOSMATERIAL']: 
                if id_node in self.__unguarded_copy_db_project['PUNTOSMATERIAL'][id_MP]["POINTS"]:
                    if vox != None:                      
                        self.__unguarded_copy_db_project['PUNTOSMATERIAL'][id_MP]["POINTS"][id_node]["VELOCITY"]["X"]=vox
                    if voy != None:                      
                        self.__unguarded_copy_db_project['PUNTOSMATERIAL'][id_MP]["POINTS"][id_node]["VELOCITY"]["Y"]=voy
                    if fx != None:                      
                        self.__unguarded_copy_db_project['PUNTOSMATERIAL'][id_MP]["POINTS"][id_node]["FORCE"]["X"]=fx
                    if fy != None:                      
                        self.__unguarded_copy_db_project['PUNTOSMATERIAL'][id_MP]["POINTS"][id_node]["FORCE"]["Y"]=fy
                        
            return True
        except BaseException as err:
            print("[Doc: {}] Error al actualizar registro en <PUNTOSMATERIAL> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False
    ###############################################################################
	# ::::::::::::::::::::       MÉTODOS DB BOUDARY     ::::::::::::::::::::
    ###############################################################################
       
    def createBoundaryDB(self, id_boundary, name, nodes,restrictionX, restrictionY):    
        
        try:                 
            self.__unguarded_copy_db_project['CONTORNOS'][id_boundary] = {
                "NAME": name,
                "NODES": nodes,
                "Tx": restrictionX,
                "Ty": restrictionY
            }
            
            return True
        
        except BaseException as err:
            print("[Doc: {}] Error al agregar registro en <CONTORNOS> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False    
     
    def readBoundaryDB(self):
        """
        Lee los puntos materiales almacenados en la base de datos del proyecto actual.
        Returns:
            (dict): Diccionario con los puntos materiales del proyecto.
        """ 
        return self.__unguarded_copy_db_project['CONTORNOS']
    
    def updateBoundaryDB(self,id_boundary, name=None, nodes=None, restrictionX=None, restrictionY=None):

        try: 
            if id_boundary in self.__unguarded_copy_db_project['CONTORNOS']: 
                if name != None:                      
                    self.__unguarded_copy_db_project['CONTORNOS'][id_boundary]["NAME"]=name
                if nodes != None:   
                    self.__unguarded_copy_db_project['CONTORNOS'][id_boundary]["NODES"]=nodes
                if restrictionX != None:   
                    self.__unguarded_copy_db_project['CONTORNOS'][id_boundary]["Tx"]=restrictionX
                if restrictionY != None:   
                    self.__unguarded_copy_db_project['CONTORNOS'][id_boundary]["Ty"]=restrictionY

            return True
        except BaseException as err:
            print("[Doc: {}] Error al actualizar registro en <PUNTCONTORNOSOSMATERIAL> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False    
    
    def deleteBoundaryDB(self, id_boundary):

        try:            
            if id_boundary in self.__unguarded_copy_db_project['CONTORNOS']:
                del self.__unguarded_copy_db_project['CONTORNOS'][id_boundary]    
                print("ok delete")         
            return True
        except BaseException as err:
            print("[Doc: {}] Error al eliminar registro en <CONTORNOS> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False    
        
    # ::::::::::::::::::::        ETAPAS DE ANALISIS       ::::::::::::::::::::
    # CONFIGANALISIS = {"ETAPAS": [...], "REANUDAR_DESDE": 0}. Los proyectos
    # viejos pueden traer además ANALISISCUASIESTATICO: ya no se lee.
    def readStagesDB(self):
        """Lee la lista de etapas de análisis (CONFIGANALISIS.ETAPAS).

        Returns:
            (list | None): lista de dicts de etapas, o None si el proyecto
            no tiene la clave ETAPAS (proyecto antiguo, requiere migración).
        """
        return self.__unguarded_copy_db_project['CONFIGANALISIS'].get('ETAPAS', None)

    def updateStagesDB(self, stages_list):
        """Sobrescribe la lista de etapas de análisis.

        Args:
            stages_list (list): lista de dicts de etapas (AnalysisStage.to_dict()).
        Returns:
            bool: True si fue exitoso, False en caso de error.
        """
        try:
            self.__unguarded_copy_db_project['CONFIGANALISIS']['ETAPAS'] = stages_list
            return True
        except BaseException as err:
            print("[Doc: {}] Error al actualizar <CONFIGANALISIS.ETAPAS> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err), err))
            return False

    def readResumeFromDB(self):
        """Etapa desde la que se debe reanudar el análisis.

        Returns:
            (int): 0 = correr desde el inicio; N >= 2 = arrancar en la etapa N
            usando el checkpoint guardado al terminar la etapa N-1.
        """
        try:
            return int(self.__unguarded_copy_db_project['CONFIGANALISIS'].get('REANUDAR_DESDE', 0) or 0)
        except BaseException:
            return 0

    def updateResumeFromDB(self, resume_from):
        """Guarda la etapa desde la que se reanudará el análisis."""
        try:
            self.__unguarded_copy_db_project['CONFIGANALISIS']['REANUDAR_DESDE'] = int(resume_from or 0)
            return True
        except BaseException as err:
            print("[Doc: {}] Error al actualizar <CONFIGANALISIS.REANUDAR_DESDE> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err), err))
            return False

    # Selección del panel Ejecutar y fps: CONFIGANALISIS.PUNTOSMATERIAL_ANALISIS,
    # CONTORNOS_ANALISIS (listas de ids) y FPS. Los proyectos que no las traen
    # devuelven None (el controlador toma entonces lo de los resultados).
    def readAnalysisValueDB(self, key):
        return self.__unguarded_copy_db_project['CONFIGANALISIS'].get(key, None)

    def updateAnalysisValueDB(self, key, value):
        try:
            self.__unguarded_copy_db_project['CONFIGANALISIS'][key] = value
            return True
        except BaseException as err:
            print("[Doc: {}] Error al actualizar <CONFIGANALISIS.{}> de la base de datos".format(self.__name_doc_py, key))
            print("[Tipo: {}, Erro: {}]".format(type(err), err))
            return False



	# ::::::::::::::::::::       MÉTODOS DB RESULTADOS     ::::::::::::::::::::

    def readResultDataBaseDB(self):
        """return  analysis_result_nodes"""
        return self.__unguarded_copy_db_project['RESULTADOS']['DATOSBASE']
    
    def readResultPropetiesDB(self):
        """return  analysis_result_nodes"""
        return self.__unguarded_copy_db_project['RESULTADOS']['MATERIALES']
    
    def readResultPointsMaterialDB(self):
        """return  analysis_result_nodes"""
        return self.__unguarded_copy_db_project['RESULTADOS']['PUNTOSMATERIAL']
    
    def readResultMeshBackDB(self):
        """return  analysis_result_nodes"""
        return self.__unguarded_copy_db_project['RESULTADOS']['MALLAFONDO']
    
    def readResultBoundaryDB(self):
        """return  analysis_result_nodes"""
        return self.__unguarded_copy_db_project['RESULTADOS']['CONTORNOS']
    
    def readResultDataTimesDB(self):
        """return  analysis_result_nodes"""
        return self.__unguarded_copy_db_project['RESULTADOS']['DATOSTIEMPOS']
           
    def readResultTimesDB(self):
        """return  analysis_times"""
        analysis_times = self.__unguarded_copy_db_project['RESULTADOS']['TIEMPOSANALISIS']
        return analysis_times

    def readResultTimesGraphicDB(self):
        """return  analysis_times"""
        analysis_times = self.__unguarded_copy_db_project['RESULTADOS']['TIEMPOSGRAFICAR']
        return analysis_times

    def readResultMinDB(self):
        """return  analysis_result_min"""
        analysis_result_min = self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS']
        return analysis_result_min
    
    def readResultMaxDB(self):
        """return  analysis_result_max"""
        analysis_result_max = self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS']
        return analysis_result_max
        
    def readResultNodesDB(self):
        """ return  analysis_result_nodes"""
        return self.__unguarded_copy_db_project['RESULTADOS']['RESULTADOSNODOS']
    
    def addResultNodeDB(self, id_result_node, material_node, corx, cory,
             sigxx, sigyy, sigxy,
             epsexx, epseyy, epsexy, 
             epspxx, epspyy, epspxy,
             velxx, velyy,  velxy,
             desplxx, desplyy, desplxy,
             eqplas, presporos=None):
        try:
            node = self.__unguarded_copy_db_project['RESULTADOS']['RESULTADOSNODOS'][id_result_node] = {
                "MATERIAL": material_node,
                "CORX": corx,
                "CORY": cory,
                "SIGXX": sigxx,
                "SIGYY": sigyy,
                "SIGXY": sigxy,
                "EPSEXX": epsexx,
                "EPSEYY": epseyy,
                "EPSEXY": epsexy,
                "EPSPXX": epspxx,
                "EPSPYY": epspyy,
                "EPSPXY": epspxy,
                "VELXX": velxx,
                "VELYY": velyy,
                "VELXY": velxy,
                "DESPLXX": desplxx,
                "DESPLYY": desplyy,
                "DESPLXY": desplxy,
                "EQPLAS": eqplas
            }
            # Presión de poros (kPa, + compresión): solo la escriben los
            # análisis que la calculan; los resultados viejos no la tienen.
            if presporos is not None:
                node["PRESIONPOROS"] = presporos

            return True
            
        except BaseException as err:
            print("[Doc: {}] Error al agregar registro en <RESULTADOS> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False    
        
    def addResultPropertyDB(self, id_property, name, color, modulus_elasticity, 
                            poisson_ratio, cohesion, friction_angle, 
                            density,  angle_dilatancy, model="MOHR_COULOMB"):
        try:                 
            self.__unguarded_copy_db_project['RESULTADOS']['MATERIALES'][id_property] = {
                "MODELO": model,                                #MOHR_COULOMB | ELASTICO
                "NAME": name,
                "COLOR": color,
                "MODULOELASTICIDAD": modulus_elasticity,        #E KPa
                "RELACIONPOISSON": poisson_ratio,               #v -/-
                "COHESION": cohesion,                           #C' KPa
                "ANGULOFRICCION": friction_angle,               #Phi °
                "DENSIDAD": density,                            #P kg/m3
                "ANGULODILATANCIA": angle_dilatancy             #Psi °
            }
            
            return True
        
        except BaseException as err:
            print("[Doc: {}] Error al agregar registro en <RESULTADOS> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False
        
    def addResultPointMaterialDB(self, id_MP, name, points,id_property):
        try:                 
            self.__unguarded_copy_db_project['RESULTADOS']['PUNTOSMATERIAL'][id_MP] = {
                "NAME": name,
                "POINTS": points,
                "IDPROPIEDAD": id_property
            }
            
            return True
        
        except BaseException as err:
            print("[Doc: {}] Error al agregar registro en <RESULTADOS> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False
        
    def addResultBoundaryDB(self, id_boundary, name, nodes, restrictionX, restrictionY):
        try:                 
            self.__unguarded_copy_db_project['RESULTADOS']['CONTORNOS'][id_boundary] = {
                "NAME": name,
                "NODES": nodes,
                "Tx": restrictionX,
                "Ty": restrictionY
            }
            
            return True
        
        except BaseException as err:
            print("[Doc: {}] Error al agregar registro en <RESULTADOS> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False

    
    def updateResultDataBaseDB(self, gravity=None, dampfac=None,
                               stages=None, stages_frames=None):
        try:
            self.__unguarded_copy_db_project['RESULTADOS']['DATOSBASE']["GRAVEDAD"]= gravity
            self.__unguarded_copy_db_project['RESULTADOS']['DATOSBASE']["DAMPFAC"]=          dampfac
            # Etapas ejecutadas y a qué rango de frames corresponde cada una
            self.__unguarded_copy_db_project['RESULTADOS']['DATOSBASE']["ETAPAS"] = stages if stages is not None else []
            self.__unguarded_copy_db_project['RESULTADOS']['DATOSBASE']["ETAPAS_FRAMES"] = stages_frames if stages_frames is not None else []
            return True
        except BaseException as err:
            print("[Doc: {}] Error al agregar registro en <RESULTADOS> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False

    def updateResultMeshBackDB(self, size_dx, size_dy, size_element,nodes,elements,
                               nodes_boundary_top,nodes_boundary_bottom,
                               nodes_boundary_left,nodes_boundary_right):
        try:                
            self.__unguarded_copy_db_project['RESULTADOS']['MALLAFONDO']["SIZEDX"]=size_dx
            self.__unguarded_copy_db_project['RESULTADOS']['MALLAFONDO']["SIZEDY"]=size_dy
            self.__unguarded_copy_db_project['RESULTADOS']['MALLAFONDO']["SIZEELEMENT"]=size_element
            self.__unguarded_copy_db_project['RESULTADOS']['MALLAFONDO']["NODES"]=nodes
            self.__unguarded_copy_db_project['RESULTADOS']['MALLAFONDO']["ELEMENTS"]=elements
            self.__unguarded_copy_db_project['RESULTADOS']['MALLAFONDO']["NODESBOUNDARYTOP"]=nodes_boundary_top
            self.__unguarded_copy_db_project['RESULTADOS']['MALLAFONDO']["NODESBOUNDARYBOTTOM"]=nodes_boundary_bottom
            self.__unguarded_copy_db_project['RESULTADOS']['MALLAFONDO']["NODESBOUNDARYLEFT"]=nodes_boundary_left
            self.__unguarded_copy_db_project['RESULTADOS']['MALLAFONDO']["NODESBOUNDARYRIGHT"]=nodes_boundary_right

            return True
        
        except BaseException as err:
            print("[Doc: {}] Error al agregar registro en <RESULTADOS> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False
        
    def updateResultDataTimesDB(self, id_material, courant_number, analysis_time, fps, dt_analysis, dt_graphic, analysis_steps, graphic_steps, speed_cp, time_reached):
        try:       
            self.__unguarded_copy_db_project['RESULTADOS']['DATOSTIEMPOS']["MATERIAL"]=id_material
            self.__unguarded_copy_db_project['RESULTADOS']['DATOSTIEMPOS']["NUMEROCOURANT"]=courant_number
            self.__unguarded_copy_db_project['RESULTADOS']['DATOSTIEMPOS']["TIEMPOANALISIS"]=analysis_time
            self.__unguarded_copy_db_project['RESULTADOS']['DATOSTIEMPOS']["FPS"]=fps
            self.__unguarded_copy_db_project['RESULTADOS']['DATOSTIEMPOS']["DTANALISIS"]=dt_analysis
            self.__unguarded_copy_db_project['RESULTADOS']['DATOSTIEMPOS']["DTGRAFICAR"]=dt_graphic
            self.__unguarded_copy_db_project['RESULTADOS']['DATOSTIEMPOS']["PASOSANALISIS"]=analysis_steps
            self.__unguarded_copy_db_project['RESULTADOS']['DATOSTIEMPOS']["PASOSGRAFICAR"]=graphic_steps
            self.__unguarded_copy_db_project['RESULTADOS']['DATOSTIEMPOS']["VELOCIDADCP"]=speed_cp
            self.__unguarded_copy_db_project['RESULTADOS']['DATOSTIEMPOS']["TIEMPOALCANZADO"]=time_reached
            return True        
        except BaseException as err:
            print("[Doc: {}] Error al agregar registro en <RESULTADOS> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False
       
    def updateResultTimesDB(self, analysis_times=None, ):
        try:             
            if analysis_times != None:   
                self.__unguarded_copy_db_project['RESULTADOS']['TIEMPOSANALISIS'] = analysis_times
            return True
        except BaseException as err:
            print("[Doc: {}] Error al actualizar registro en <RESULTADOS> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False    
    
    def updateResultTimeGraphicDB(self, graphic_time=None, ):
        try:             
            if graphic_time != None:   
                self.__unguarded_copy_db_project['RESULTADOS']['TIEMPOSGRAFICAR'] = graphic_time
            return True
        except BaseException as err:
            print("[Doc: {}] Error al actualizar registro en <RESULTADOS> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False    

    def updateResultMinDB(self, corx=None, cory=None,
                          sigxx=None, sigyy=None, sigxy=None,
                          epsexx=None, epseyy=None, epsexy=None, 
                          epspxx=None, epspyy=None, epspxy=None,
                          velxx = None, velyy = None, velxy = None,
                          desplxx = None, desplyy = None, desplxy = None,
                          eqplas = None, presporos = None):
        try:
            if presporos != None:
                self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS']['PRESIONPOROS'] = presporos
            if corx != None:   
                self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS']['CORX'] = corx
            if cory != None:
                self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS']['CORY'] = cory
            if sigxx != None:
                self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS']['SIGXX'] = sigxx
            if sigyy != None:
                self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS']['SIGYY'] = sigyy
            if sigxy != None:
                self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS']['SIGXY'] = sigxy
            if epsexx != None:
                self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS']['EPSEXX'] = epsexx
            if epseyy != None:
                self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS']['EPSEYY'] = epseyy
            if epsexy != None:
                self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS']['EPSEXY'] = epsexy
            if epspxx != None:
                self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS']['EPSPXX'] = epspxx
            if epspyy != None:
                self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS']['EPSPYY'] = epspyy
            if epspxy != None:
                self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS']['EPSPXY'] = epspxy 
            if velxy != None: 
                self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS']['VELXY'] = velxy
            if velxx != None:
                self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS']['VELXX'] = velxx               
            if velyy != None:
                self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS']['VELYY'] = velyy  
            if desplxx != None:
                self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS']['DESPLXX'] = desplxx
            if desplyy != None:
                self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS']['DESPLYY'] = desplyy
            if desplxy != None:
                self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS']['DESPLXY'] = desplxy
            if eqplas != None:
                self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS']['EQPLAS'] = eqplas                    
            return True
        except BaseException as err:
            print("[Doc: {}] Error al actualizar registro en <RESULTADOS> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False       

    def updateResultMaxDB(self, corx=None, cory=None,
                          sigxx=None, sigyy=None, sigxy=None,
                          epsexx=None, epseyy=None, epsexy=None,
                          epspxx=None, epspyy=None, epspxy=None,
                          velxx=None, velyy=None,  velxy=None,
                          desplxx=None, desplyy=None, desplxy=None,
                          eqplas=None, presporos=None):
            try:
                if presporos != None:
                    self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS']['PRESIONPOROS'] = presporos

                if corx != None:   
                    self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS']['CORX'] = corx
                if cory != None:
                    self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS']['CORY'] = cory
                if sigxx != None:
                    self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS']['SIGXX'] = sigxx
                if sigyy != None:
                    self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS']['SIGYY'] = sigyy
                if sigxy != None:
                    self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS']['SIGXY'] = sigxy
                if epspxx != None:
                    self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS']['EPSPXX'] = epspxx
                if epspyy != None:
                    self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS']['EPSPYY'] = epspyy
                if epspxy != None:
                    self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS']['EPSPXY'] = epspxy
                if epsexx != None:
                    self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS']['EPSEXX'] = epsexx
                if epseyy != None:
                    self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS']['EPSEYY'] = epseyy
                if epsexy != None:
                    self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS']['EPSEXY'] = epsexy
                if velxy != None:
                    self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS']['VELXY'] = velxy
                if velxx != None:
                    self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS']['VELXX'] = velxx
                if velyy != None:
                    self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS']['VELYY'] = velyy
                if desplxx != None:
                    self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS']['DESPLXX'] = desplxx
                if desplyy != None:
                    self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS']['DESPLYY'] = desplyy
                if desplxy != None:
                    self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS']['DESPLXY'] = desplxy
                if eqplas != None:
                    self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS']['EQPLAS'] = eqplas
                    
                return True
            except BaseException as err:
                print("[Doc: {}] Error al actualizar registro en <RESULTADOS> de la base de datos".format(self.__name_doc_py))
                print("[Tipo: {}, Erro: {}]".format(type(err),err))
                return False
    
    
    def deleteAllResultDB(self):

        try:     
            self.__unguarded_copy_db_project['RESULTADOS']['DATOSBASE'] = {}
            self.__unguarded_copy_db_project['RESULTADOS']['MATERIALES'] = {}
            self.__unguarded_copy_db_project['RESULTADOS']['PUNTOSMATERIAL'] = {}
            self.__unguarded_copy_db_project['RESULTADOS']['MALLAFONDO'] = {}
            self.__unguarded_copy_db_project['RESULTADOS']['CONTORNOS'] = {}
            self.__unguarded_copy_db_project['RESULTADOS']['DATOSTIEMPOS'] = {}
            self.__unguarded_copy_db_project['RESULTADOS']['TIEMPOSANALISIS'] = []
            self.__unguarded_copy_db_project['RESULTADOS']['TIEMPOSGRAFICAR'] = []
            self.__unguarded_copy_db_project['RESULTADOS']['MINIMOSRESULTADOS'] = {}
            self.__unguarded_copy_db_project['RESULTADOS']['MAXIMOSRESULTADOS'] = {}
            self.__unguarded_copy_db_project['RESULTADOS']['RESULTADOSNODOS'] = {}
            return True
        except BaseException as err:
            print("[Doc: {}] Error al eliminar registro en <RESULTADOS> de la base de datos".format(self.__name_doc_py))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            return False    
        
    
    ###############################################################################
	# ::::::::::::::::::::          MÉTODOS  GENERALES         ::::::::::::::::::::
	###############################################################################
    def checkProjectChanges(self):
        
        """ Verifica si hay cambios en el proyecto.

        Returns:
            (bool):
                : True >> si hay cambios en el proyecto
                : False >> si no hay cambios en el proyecto

        """

        if(self.__original_copy_db_project == self.__unguarded_copy_db_project):
            return False
        else:
            return True

    def saveDataDb(self):
        """Guarda la información de la copia sin guardar en la db del proyecto.
        
        Returns:
            (bool): 
                : True >> si se guardo correctamente en la base de datos
                : False >> si no se guardo correctamente en la base de datos

                
        """

        BD=self.__path_db_project

        if QFile.exists(BD):		  
            #try:
                # se guarda en el archivo                
                
                with open(BD, 'w', encoding='utf-8') as a:
                    a.write(json.dumps(self.__unguarded_copy_db_project)) 
                    a.close()
                            
                # se actualiza la copia original
                with open(BD, 'r', encoding='utf-8') as b: 
                    self.__original_copy_db_project = json.load(b)
                    b.close()
                print("Guardo correctamente en la base de datos")  
                validacion=True
            
            #except BaseException as err:
            #    print("[Doc: {}]  Error al agregar registro en <CONFIGURACION> de la base de datos {}".format(self.__name_doc_py,BD))
            #    print("[Tipo: {}, Erro: {}]".format(type(err),err))
            #    validacion=False
            
        else:  
            print("[Doc: {}] No se encontró la base de datos de {}".format(self.__name_doc_py,BD))          
            validacion=False
        return validacion

    def projectSaveAs(self, new_path_file):  
        """Guarda la información de la copia sin guardar en la nueva ruta de la db del proyecto.

        Args:
            new_path_file(str): Ruta para crear el archivo.

        Returns:
            (bool): 
                : True >> si se guardo correctamente en la base de datos
                : False >> si no se guardo correctamente en la base de datos

        """

        BD=new_path_file	  
        try:
            # se guarda en el archivo
            with open(BD, 'w', encoding='utf-8') as a:
                a.write(json.dumps(self.__unguarded_copy_db_project)) 
                a.close()
            print("Guardo como, correctamente en la base de datos")   
            
            validacion=True
        
        except BaseException as err:
            print("[Doc: {}]  Error al guardar como {}".format(self.__name_doc_py,BD))
            print("[Tipo: {}, Erro: {}]".format(type(err),err))
            validacion=False
        
        return validacion


