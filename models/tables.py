# -*- coding: utf-8 -*-
Filmes = db.define_table('filmes',
    Field('titulo', 'string', label = 'Título'),
    Field('lancamento', 'integer', label = 'Lançamento'),
    Field('duracao', 'integer', label = 'Duração'),
    Field('generos', 'list:string', label = 'Gêneros'),
    Field('diretor', 'string', label = 'Diretor'),
    Field('capa', 'upload', label = 'Capa'),
    Field('data_cadastro', 'datetime', label = 'Data de Cadastro')
)