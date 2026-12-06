from sqlalchemy import Column, ForeignKey, DateTime, Integer, String, create_engine, func
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

Base = declarative_base()


class Workspace(Base):
    __tablename__ = "workspaces"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    time = Column(DateTime, default=func.now())

    bookmarks = relationship(
        "Bookmark", back_populates="workspace_rel", cascade="all, delete-orphan"
    )


class Bookmark(Base):
    __tablename__ = "bookmarks"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    url = Column(String, nullable=False)
    tags = Column(String)
    time = Column(DateTime, default=func.now())

    workspace_id = Column(Integer, ForeignKey("workspaces.id"), nullable=False)
    workspace_rel = relationship("Workspace", back_populates="bookmarks")


class Almacen:
    def __init__(self, name_db):
        self.name_db = name_db
        self.engine = create_engine(f"sqlite:///{self.name_db}", echo=False)
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)

    @staticmethod
    def _limpiar(texto):
        return (texto or "").strip() or None

    def guardar_bm(self, name, url, tags, workspace):
        workspace = self._limpiar(workspace)

        with self.Session() as sesion:
            ws = sesion.query(Workspace).filter_by(name=workspace).first()

            if not ws:
                ws = Workspace(name=workspace)
                sesion.add(ws)
                sesion.commit()

            sesion.add(Bookmark(name=name, url=url, tags=tags, workspace_id=ws.id))
            sesion.commit()

            return workspace


    def consultar_bm(self, workspace=None, nombre=None, enlace=None, etiquetas=None, fecha=None):
        workspace = self._limpiar(workspace)
        nombre = self._limpiar(nombre)
        enlace = self._limpiar(enlace)
        etiquetas = self._limpiar(etiquetas)
        fecha = self._limpiar(fecha)

        with self.Session() as sesion:
            query = sesion.query(Bookmark)

            # Filtrar por Workspace
            if workspace:
                query = query.join(Bookmark.workspace_rel).filter(
                    Workspace.name == workspace
                )

            # Filtrar por Nombre
            if nombre:
                query = query.filter(Bookmark.name.like(f"%{nombre}%"))

            # Filtrar por Enlace
            if enlace:
                query = query.filter(Bookmark.url.like(f"%{enlace}%"))

            # Filtrar por Etiquetas
            if etiquetas:
                query = query.filter(Bookmark.tags.like(f"%{etiquetas}%"))

            # Filtrar por Fecha / Hora
            if fecha:
                query = query.filter(Bookmark.time.like(f"%{fecha}%"))

            resultados = query.all()

            return [
                {
                    "id": b.id,
                    "name": b.name,
                    "url": b.url,
                    "tags": b.tags,
                    "time": str(b.time) if b.time else "",
                    "workspace": b.workspace_rel.name,
                }
                for b in resultados
            ]

    def obtener_bm(self, id_marcador):
        with self.Session() as sesion:
            b = sesion.query(Bookmark).filter_by(id=id_marcador).first()
            if not b:
                return None
            return {
                "id": b.id,
                "name": b.name,
                "url": b.url,
                "tags": b.tags,
                "workspace": b.workspace_rel.name,
            }
        
    def eliminar_bm(self, id_marcador):
        with self.Session() as sesion:
            marcador = sesion.query(Bookmark).filter_by(id=id_marcador).first()
            if marcador:
                sesion.delete(marcador)
                sesion.commit()
                return True
            return False

    def actualizar_bm(self, id_marcador, url=None, name=None, tags=None, workspace=None):
        with self.Session() as sesion:
            marcador = sesion.query(Bookmark).filter_by(id=id_marcador).first()

            if not marcador:
                return False

            if url is not None:
                marcador.url = url

            if name is not None:
                marcador.name = name

            if tags is not None:
                marcador.tags = tags

            if workspace is not None:
                ws = sesion.query(Workspace).filter_by(name=workspace).first()
                if not ws:
                    ws = Workspace(name=workspace)
                    sesion.add(ws)
                    sesion.flush()
                marcador.workspace_rel = ws

            sesion.commit()
            return True


    # Workspaces
    def consultar_ws(self): 
        with self.Session() as sesion: 
            workspaces = sesion.query(Workspace).all()
            return [
                {"id": w.id, "name": w.name, "bookmarks": len(w.bookmarks)}
                for w in workspaces
            ]

    def obtener_ws(self, id_ws):
        with self.Session() as sesion:
            ws = sesion.query(Workspace).filter_by(id=id_ws).first()
            if not ws:
                return None
            return {"id": ws.id, "name": ws.name}

    def eliminar_ws(self, id_ws):
        with self.Session() as sesion:
            ws = sesion.query(Workspace).filter_by(id=id_ws).first()

            if not ws:
                return False

            sesion.delete(ws)
            sesion.commit()
            return True
        
    def renombrar_ws(self, id_ws, nombre):
        with self.Session() as sesion:
            ws = sesion.query(Workspace).filter_by(id=id_ws).first()

            if not ws:
                return False

            ws.name = nombre
            sesion.commit()
            return True
        
    def obtener_ws_por_nombre(self, nombre):
        with self.Session() as sesion:
            ws = sesion.query(Workspace).filter_by(name=nombre).first()
            if not ws:
                return None
            return {"id": ws.id, "name": ws.name}
        