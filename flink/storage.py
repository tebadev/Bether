from datetime import datetime

from sqlalchemy import Column, ForeignKey, DateTime, Integer, String, create_engine, func
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

Base = declarative_base()


class Workspace(Base):
    __tablename__ = "workspaces"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    time = Column(DateTime, default=func.now())

    bookmarks = relationship("Bookmark", back_populates="workspace_rel")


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
    def __init__(self, name_db, registro):
        self.name_db = name_db
        self.registro = registro
        self.engine = create_engine(f"sqlite:///{self.name_db}", echo=False)
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)

    def guardar(self, name, url, tags="", workspace="All"):
        if not workspace or not workspace.strip():
            workspace = "All"
        else:
            workspace = workspace.strip()

        with self.Session() as sesion:
            ws = sesion.query(Workspace).filter_by(name=workspace).first()

            if not ws:
                ws = Workspace(name=workspace)
                sesion.add(ws)
                sesion.commit()

            sesion.add(Bookmark(name=name, url=url, tags=tags, workspace_id=ws.id))
            sesion.commit()

            self.registro.registrar(f"Marcador '{name}' guardado correctamente.")
            return workspace


    def consultar(
        self,
        workspace=None,
        nombre=None,
        enlace=None,
        etiquetas=None,
        fecha=None,
    ):
        with self.Session() as sesion:
            query = sesion.query(Bookmark)

            # Filtrar por Workspace
            if workspace and workspace.strip():
                workspace = workspace.strip()
                query = query.join(Bookmark.workspace_rel).filter(
                    Workspace.name == workspace
                )

            # Filtrar por Nombre
            if nombre and nombre.strip():
                query = query.filter(Bookmark.name.like(f"%{nombre.strip()}%"))

            # Filtrar por Enlace
            if enlace and enlace.strip():
                query = query.filter(Bookmark.url.like(f"%{enlace.strip()}%"))

            # 4. Filtrar por Etiquetas
            if etiquetas and etiquetas.strip():
                tags_limpios = etiquetas.strip()
                query = query.filter(Bookmark.tags.like(f"%{tags_limpios}%"))

            # 5. Filtrar por Fecha / Hora (Ignora los segundos si buscas por día o hora)
            if fecha and fecha.strip():
                query = query.filter(Bookmark.time.like(f"%{fecha.strip()}%"))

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

    def eliminar(self, id_marcador):
        with self.Session() as sesion:
            marcador = sesion.query(Bookmark).filter_by(id=id_marcador).first()
            if marcador:
                sesion.delete(marcador)
                sesion.commit()
                return True
            return False