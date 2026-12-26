# Old names and new names of tables, fields and codes

Version 1 (Spanish) to version 2 (English). Generated from `tools/names.py`. Identifiers P-, E-, C-, F- and L- are unchanged.

## ROOT

| Old | New |
|---|---|
| `esquema` | `schema` |
| `lote` | `batch` |
| `informe` | `reports` |
| `notas` | `notes` |
| `fuentes` | `sources` |
| `personas` | `persons` |
| `colectivos` | `collectives` |
| `eventos` | `events` |
| `hechos` | `claims` |
| `no_misma` | `not_same` |
| `correcciones` | `corrections` |
| `novedad` | `novelty` |
| `descartes` | `discarded` |

## SOURCE

| Old | New |
|---|---|
| `signatura` | `shelfmark` |
| `titulo` | `title` |
| `tipo` | `type` |
| `fecha` | `date` |
| `url` | `url` |
| `id_pares` | `pares_id` |
| `metodo` | `method` |
| `pagina` | `page` |
| `copia_de` | `copy_of` |
| `nota` | `note` |

## PERSON

| Old | New |
|---|---|
| `nombre` | `name` |
| `descriptor` | `descriptor` |
| `grafias` | `spellings` |
| `alias` | `aliases` |
| `sexo` | `sex` |
| `nivel` | `level` |
| `motivo` | `reason` |
| `distinguir` | `not_to_confuse_with` |
| `resumen` | `summary_es` |
| `historia` | `life_story_es` |
| `sensible` | `sensitive` |
| `nota` | `note` |
| `clave_origen` | `origin_key` |

## COLLECTIVE

| Old | New |
|---|---|
| `descripcion` | `description_es` |
| `tipo` | `type` |
| `n` | `n` |
| `n_min` | `n_min` |
| `n_max` | `n_max` |
| `lugar` | `place` |
| `fecha` | `date` |
| `grupos` | `groups` |
| `nivel` | `level` |
| `nota` | `note` |
| `f` | `source` |

## EVENT

| Old | New |
|---|---|
| `respuesta` | `response` |
| `dice` | `speaker` |
| `dice_quien` | `speaker_id` |
| `titulo` | `title_es` |
| `tipo` | `type` |
| `subtipo` | `subtype` |
| `fecha` | `date` |
| `fecha_fin` | `date_end` |
| `lugar` | `place` |
| `lugar_efecto` | `place_affected` |
| `realidad` | `reality` |
| `descripcion` | `description_es` |
| `nivel` | `level` |
| `motivo` | `reason` |
| `grupos` | `groups` |
| `impactos` | `impacts` |
| `f` | `source` |
| `pag` | `page` |
| `cita` | `quote` |
| `lectura` | `reading_confidence` |
| `interp` | `interpretation_confidence` |
| `sensible` | `sensitive` |
| `estado` | `status` |
| `nota` | `note` |

## IMPACT

| Old | New |
|---|---|
| `grupo` | `group_code` |
| `plano` | `domain` |
| `direccion` | `direction` |
| `mecanismo` | `mechanism` |
| `alcance_dispuesto` | `scope_ordered` |
| `alcance_documentado` | `scope_documented` |
| `base` | `basis` |
| `cita` | `quote` |
| `n` | `n` |
| `nota` | `note` |
| `objeto` | `target` |
| `agente` | `agent` |

## CLAIM

| Old | New |
|---|---|
| `de` | `subject` |
| `que` | `predicate` |
| `a` | `object` |
| `valor` | `value` |
| `termino` | `term` |
| `fecha` | `date` |
| `fecha_fin` | `date_end` |
| `fecha_dicho` | `date_said` |
| `lugar` | `place` |
| `f` | `source` |
| `pag` | `page` |
| `cita` | `quote` |
| `metodo` | `method` |
| `lectura` | `reading_confidence` |
| `interp` | `interpretation_confidence` |
| `modalidad` | `modality` |
| `dice` | `speaker` |
| `dice_quien` | `speaker_id` |
| `oido_de` | `heard_from` |
| `coaccion` | `coercion` |
| `postura` | `stance` |
| `base` | `basis` |
| `prob` | `probability` |
| `argumentos` | `arguments` |
| `estado` | `status` |
| `motivo` | `reason` |
| `alternativa` | `alternative_reading` |
| `no_calcular` | `exclude_from_dates` |
| `nota` | `note` |
| `alega` | `grounds` |

## CORRECTION

| Old | New |
|---|---|
| `sobre` | `about` |
| `que` | `what` |
| `antes` | `before` |
| `ahora` | `after` |
| `causa` | `cause` |
| `motivo` | `reason` |
| `fichero` | `file` |

## NOVELTY

| Old | New |
|---|---|
| `sobre` | `about` |
| `p` | `probability` |
| `alcance` | `scope` |
| `nota` | `note` |
| `publicado_en` | `published_in` |

## DISCARDED

| Old | New |
|---|---|
| `que` | `what` |
| `motivo` | `reason` |

## NOT_SAME

| Old | New |
|---|---|
| `ids` | `ids` |
| `motivo` | `reason` |

## DECISION

| Old | New |
|---|---|
| `id` | `id` |
| `tipo` | `type` |
| `ids` | `ids` |
| `prob` | `probability` |
| `motivo` | `reason` |
| `autor` | `author` |
| `argumentos` | `arguments` |
| `hechos` | `claims` |
| `estado` | `status` |
| `persona` | `person` |
| `de` | `subject` |
| `que` | `predicate` |
| `a` | `object` |
| `valor` | `value` |
| `anula` | `cancels` |
| `nombre` | `name` |
| `sexo` | `sex` |
| `resumen` | `summary_es` |
| `historia` | `life_story_es` |
| `nivel` | `level` |
| `distinguir` | `not_to_confuse_with` |

## SEARCH

| Old | New |
|---|---|
| `id` | `id` |
| `pregunta` | `question` |
| `donde` | `where_searched` |
| `ambito` | `period` |
| `via` | `route` |
| `terminos` | `terms` |
| `estado` | `status` |
| `limite` | `limits` |
| `grupos` | `groups` |
| `informe` | `report` |

## HYPOTHESIS

| Old | New |
|---|---|
| `id` | `id` |
| `asunto` | `topic` |
| `clase` | `kind` |
| `version` | `version` |
| `fecha_version` | `version_date` |
| `autor` | `author` |
| `tesis` | `thesis` |
| `ambito` | `period` |
| `rivales` | `rivals` |
| `a_favor` | `evidence_for` |
| `en_contra` | `evidence_against` |
| `que_la_cambiaria` | `what_would_change_it` |
| `estado` | `status` |

## PLACE

| Old | New |
|---|---|
| `id` | `id` |
| `nombre` | `name` |
| `tipo` | `type` |
| `provincia` | `province` |
| `region` | `region` |
| `pais` | `country` |
| `lat` | `lat` |
| `lon` | `lon` |
| `radio_km` | `radius_km` |
| `coord_origen` | `coordinate_origin` |
| `revisada` | `checked` |
| `nota` | `note` |

## PLACES_FILE

| Old | New |
|---|---|
| `lugares` | `places` |
| `literales` | `wordings` |
| `sin_situar` | `not_located` |

## PREDICATE

| Old | New |
|---|---|
| `nacimiento` | `birth` |
| `bautismo` | `baptism` |
| `matrimonio` | `marriage` |
| `defuncion` | `death` |
| `entierro` | `burial` |
| `edad` | `age` |
| `natural_de` | `native_of` |
| `vecino_de` | `vecino_of` |
| `reside_en` | `resides_in` |
| `estuvo_en` | `was_in` |
| `oficio` | `occupation` |
| `estado_civil` | `marital_status` |
| `grupo` | `group` |
| `lengua` | `language` |
| `aspecto` | `appearance` |
| `traje` | `dress` |
| `firma` | `signature` |
| `bienes` | `property` |
| `salud` | `health` |
| `condena` | `sentence` |
| `declara` | `testimony` |
| `costumbre` | `custom` |
| `otro` | `other` |
| `padre_de` | `father_of` |
| `madre_de` | `mother_of` |
| `conyuge_de` | `spouse_of` |
| `pareja_de` | `partner_of` |
| `prometido_de` | `betrothed_to` |
| `hermano_de` | `sibling_of` |
| `pariente_de` | `relative_of` |
| `padrino_de` | `godparent_of` |
| `tutor_de` | `guardian_of` |
| `amo_de` | `master_of` |
| `patron_de` | `employer_of` |
| `maestro_de` | `teacher_of` |
| `socio_de` | `business_partner_of` |
| `viaja_con` | `travels_with` |
| `convive_con` | `lives_with` |
| `acusa_a` | `accuses` |
| `vinculo_de` | `tied_to` |
| `posible_misma` | `possibly_same` |
| `participa_en` | `takes_part_in` |
| `miembro_de` | `member_of` |
| `parte_de` | `part_of` |
| `causa_de` | `cause_of` |
| `responde_a` | `responds_to` |
| `ejecuta` | `carries_out` |
| `revoca` | `revokes` |
| `contradice` | `contradicts` |
| `cita` | `cites` |

## METHOD

| Old | New |
|---|---|
| `imagen` | `image` |
| `relectura_ciega` | `blind_rereading` |
| `htr` | `htr` |
| `ocr` | `ocr` |
| `catalogo` | `catalogue` |
| `indice` | `index` |
| `estudio` | `study` |
| `busqueda` | `search` |

## SOURCE_TYPE

| Old | New |
|---|---|
| `expediente` | `case_file` |
| `libro_registro` | `register` |
| `carta` | `letter` |
| `cedula` | `royal_order` |
| `partida` | `parish_entry` |
| `gaceta` | `gazette` |
| `prensa` | `press` |
| `impreso` | `early_print` |
| `libro` | `book` |
| `articulo` | `article` |
| `catalogo` | `catalogue` |
| `base_datos` | `database` |
| `otro` | `other` |

## LEVEL

| Old | New |
|---|---|
| `nucleo` | `core` |
| `limitrofe` | `borderline` |
| `contexto` | `context` |

## MODALITY

| Old | New |
|---|---|
| `consta` | `recorded` |
| `alegado` | `alleged` |
| `imputado` | `charged` |
| `sentencia` | `ruled` |
| `ordenado` | `ordered` |
| `deducido` | `deduced` |

## STATUS

| Old | New |
|---|---|
| `vigente` | `current` |
| `corregido` | `corrected` |
| `refutado` | `refuted` |
| `en_disputa` | `disputed` |
| `provisional` | `provisional` |

## SPEAKER

| Old | New |
|---|---|
| `propio` | `self` |
| `familia` | `family` |
| `vecino` | `neighbour` |
| `rumor` | `rumour` |
| `denunciante` | `complainant` |
| `parte` | `litigant` |
| `testigo` | `witness` |
| `fiscal` | `prosecutor` |
| `juez` | `judge` |
| `inquisicion` | `inquisition` |
| `administracion` | `administration` |
| `clero` | `clergy` |
| `medico` | `physician` |
| `amo` | `master` |
| `letrado` | `lawyer` |
| `prensa` | `press` |
| `estudioso` | `scholar` |
| `catalogador` | `cataloguer` |
| `investigador` | `researcher` |

## COERCION

| Old | New |
|---|---|
| `preso` | `prisoner` |
| `amenaza_tormento` | `threat_of_torture` |
| `tormento` | `torture` |
| `otra` | `other` |

## STANCE

| Old | New |
|---|---|
| `afirma` | `affirms` |
| `niega` | `denies` |
| `duda` | `doubts` |
| `impugna_motivo` | `disputes_grounds` |
| `refiere` | `reports` |

## BASIS

| Old | New |
|---|---|
| `escrito` | `written` |
| `inferido` | `inferred` |

## IMPACT_BASIS

| Old | New |
|---|---|
| `texto` | `text` |
| `consecuencia_documentada` | `documented_consequence` |
| `inferencia` | `inference` |

## ROLE

| Old | New |
|---|---|
| `afectado` | `affected` |
| `victima` | `victim` |
| `solicitante` | `petitioner` |
| `acusado` | `accused` |
| `condenado` | `convicted` |
| `denunciante` | `complainant` |
| `testigo` | `witness` |
| `juez` | `judge` |
| `ejecutor` | `enforcer` |
| `protector` | `protector` |
| `beneficiario` | `beneficiary` |
| `autor` | `author` |
| `mencionado` | `mentioned` |

## EVENT_TYPE

| Old | New |
|---|---|
| `NORMA` | `RULE` |
| `MEDIDA` | `MEASURE` |
| `CAUSA` | `PROSECUTION` |
| `PLEITO` | `LAWSUIT` |
| `GRACIA` | `GRACE` |
| `COMPETENCIA` | `JURISDICTION` |
| `RESISTENCIA` | `RESISTANCE` |
| `VIOLENCIA` | `VIOLENCE` |
| `TRATA` | `TRAFFICKING` |
| `CATASTROFE` | `CATASTROPHE` |
| `ASISTENCIA` | `RELIEF` |
| `ASOCIACION` | `ASSOCIATION` |
| `EXPEDICION` | `EXPEDITION` |
| `COTIDIANO` | `EVERYDAY` |

## REALITY

| Old | New |
|---|---|
| `constatado` | `established` |
| `alegado` | `alleged` |
| `ordenado` | `ordered` |
| `intentado` | `attempted` |
| `disputado` | `disputed` |

## DOMAIN

| Old | New |
|---|---|
| `libertad` | `liberty` |
| `vida_cuerpo` | `life_body` |
| `bienes` | `property` |
| `residencia` | `residence` |
| `oficio` | `occupation` |
| `culto` | `worship` |
| `familia` | `family` |
| `honor` | `honour` |
| `acceso_institucion` | `institutional_access` |

## DIRECTION

| Old | New |
|---|---|
| `agrava` | `worsens` |
| `alivia` | `eases` |
| `mantiene` | `maintains` |
| `mixta` | `mixed` |
| `indeterminada` | `undetermined` |

## MECHANISM

| Old | New |
|---|---|
| `prohibir` | `prohibit` |
| `castigar` | `punish` |
| `separar` | `separate` |
| `trasladar` | `relocate` |
| `gravar` | `tax` |
| `señalar` | `mark` |
| `exigir_prueba` | `demand_proof` |
| `forzar_trabajo` | `force_labour` |
| `quitar_hijos` | `remove_children` |
| `proteger` | `protect` |
| `eximir` | `exempt` |
| `reconocer` | `recognise` |
| `asistir` | `assist` |
| `admitir` | `admit` |

## GROUNDS

| Old | New |
|---|---|
| `ascendencia` | `descent` |
| `religion` | `religion` |
| `residencia` | `residence` |
| `modo_vida` | `way_of_life` |
| `oficio` | `occupation` |
| `lengua` | `language` |
| `traje` | `dress` |
| `cuerpo` | `body` |
| `documento` | `document` |
| `fama` | `reputation` |
| `color` | `colour` |
| `nacimiento` | `birthplace` |
| `enfermedad` | `illness` |
| `conducta` | `conduct` |

## RESPONSE

| Old | New |
|---|---|
| `concedida` | `granted` |
| `denegada` | `denied` |
| `parcial` | `partial` |
| `remitida` | `referred` |
| `sin_respuesta_conocida` | `no_known_answer` |

## SCOPE

| Old | New |
|---|---|
| `persona` | `person` |
| `familia` | `family` |
| `localidad` | `locality` |
| `region` | `region` |
| `reino` | `kingdom` |
| `monarquia` | `monarchy` |

## CORRECTION_CAUSE

| Old | New |
|---|---|
| `error_lectura` | `misreading` |
| `error_inferencia` | `wrong_inference` |
| `contexto_omitido` | `omitted_context` |
| `ya_publicado` | `already_published` |
| `identidad` | `identity` |
| `catalogo` | `catalogue` |

## DECISION_TYPE

| Old | New |
|---|---|
| `misma_persona` | `same_person` |
| `no_misma` | `not_same` |
| `mismo_evento` | `same_event` |
| `no_mismo_evento` | `not_same_event` |
| `refuta` | `refute` |
| `cambia_estado` | `change_status` |
| `vinculo` | `tie` |
| `anula` | `cancel` |
| `texto` | `text` |

## COLLECTIVE_TYPE

| Old | New |
|---|---|
| `cofradía` | `confraternity` |
| `concejo` | `town_council` |
| `oficio` | `trade` |
| `institución` | `institution` |
| `leprosería` | `leper_house` |
| `orden religiosa` | `religious_order` |
| `junta` | `board` |
| `hermandad` | `brotherhood` |
| `familia` | `family` |
| `convento` | `convent` |
| `aljama` | `aljama` |

## PLACE_TYPE

| Old | New |
|---|---|
| `pueblo` | `village` |
| `villa` | `town` |
| `ciudad` | `city` |
| `aldea` | `hamlet` |
| `region` | `region` |
| `comarca` | `district` |
| `isla` | `island` |
| `pais` | `country` |
| `barrio` | `neighbourhood` |
| `otro` | `other` |
| `puerto` | `port` |
| `reino` | `kingdom` |
| `provincia` | `province` |
| `mar` | `sea` |
| `edificio` | `building` |
| `monte` | `mountain` |
| `rio` | `river` |

## SEARCH_STATUS

| Old | New |
|---|---|
| `parcial` | `partial` |
| `buscado_no_hallado` | `searched_not_found` |
| `inaccesible` | `inaccessible` |
| `no_buscado` | `not_searched` |

## HYPOTHESIS_STATUS

| Old | New |
|---|---|
| `abierta` | `open` |
| `debilitada` | `weakened` |
| `abandonada` | `abandoned` |

## HYPOTHESIS_KIND

| Old | New |
|---|---|
| `fase` | `phase` |
| `integracion` | `integration` |
| `continuidad` | `continuity` |

## FOLDERS

| Old | New |
|---|---|
| `esquema/` | `schema/` |
| `herramientas/` | `tools/` |
| `datos/lotes/` | `data/batches/` |
| `datos/decisiones/` | `data/decisions/` |
| `datos/busquedas/` | `data/searches/` |
| `datos/hipotesis/` | `data/hypotheses/` |
| `datos/lugares.json` | `data/places.json` |
| `entrada/` | `incoming/` |
| `generado/` | `generated/` |
| `generado/tablas/` | `generated/tables/` |
| `generado/grafo/` | `generated/graph/` |
| `generado/web/` | `generated/web/` |
| `exportaciones/` | `exports/` |
| `auditoria/` | `audit/` |
| `lugares-trabajo/` | `places-work/` |
| `debate/` | `design-notes/` |
| `ESTADO.md` | `STATUS.md` |

## TABLES

| Old | New |
|---|---|
| `personas` | `persons` |
| `fichas` | `records` |
| `nombres` | `names` |
| `eventos` | `events` |
| `evento_versiones` | `event_versions` |
| `evento_grupo` | `event_groups` |
| `evento_impacto` | `event_impacts` |
| `colectivos` | `collectives` |
| `hechos` | `claims` |
| `fuentes` | `sources` |
| `grupos` | `groups` |
| `lugares` | `places` |
| `lugar_literales` | `place_wordings` |
| `correcciones` | `corrections` |
| `novedad` | `novelty` |
| `descartes` | `discarded` |
| `busquedas` | `searches` |
| `hipotesis` | `hypotheses` |
| `lotes` | `batches` |
| `decisiones` | `decisions` |
| `meta` | `meta` |
| `v_vinculos` | `v_ties` |
| `v_filiacion` | `v_parentage` |
| `v_atribuciones` | `v_group_claims` |
| `v_trayectorias` | `v_trajectories` |
| `v_evento_personas` | `v_event_persons` |
| `v_por_releer` | `v_to_reread` |
| `v_terminos` | `v_terms` |
| `v_recuento_grupos` | `v_group_counts` |
| `v_iniciativas` | `v_initiatives` |

## GROUP

| Old | New |
|---|---|
| `COM.AGOTE` | `COM.AGOTE` |
| `COM.XUETA` | `COM.XUETA` |
| `COM.GITANO` | `COM.GITANO` |
| `COM.MERCHERO` | `COM.MERCHERO` |
| `COM.VAQUEIRO` | `COM.VAQUEIRO` |
| `COM.PASIEGO` | `COM.PASIEGO` |
| `COM.MARAGATO` | `COM.MARAGATO` |
| `COM.MALASANGRE` | `COM.BAD_BLOOD` |
| `COM.OTRA` | `COM.OTHER` |
| `REL.JUDIO` | `REL.JEW` |
| `REL.CONVERSO` | `REL.CONVERSO` |
| `REL.JUDAIZANTE` | `REL.JUDAIZER` |
| `REL.MUDEJAR` | `REL.MUDEJAR` |
| `REL.MUSULMAN` | `REL.MUSLIM` |
| `REL.MORISCO` | `REL.MORISCO` |
| `REL.CRIPTOMUSULMAN` | `REL.SECRET_MUSLIM` |
| `REL.RENEGADO` | `REL.RENEGADE` |
| `REL.PROTESTANTE` | `REL.PROTESTANT` |
| `REL.PENITENCIADO` | `REL.PENANCED` |
| `REL.DESC_PENITENCIADO` | `REL.DESCENDANT_OF_PENANCED` |
| `JUR.ESCLAVO` | `LEG.ENSLAVED` |
| `JUR.LIBERTO` | `LEG.FREED` |
| `JUR.CAUTIVO` | `LEG.CAPTIVE` |
| `JUR.GALEOTE` | `LEG.GALLEY_CONVICT` |
| `JUR.DESTERRADO` | `LEG.BANISHED` |
| `JUR.EXPULSADO` | `LEG.EXPELLED` |
| `JUR.EXPOSITO` | `LEG.FOUNDLING` |
| `JUR.TUTELADO` | `LEG.WARD` |
| `JUR.PRESO` | `LEG.PRISONER` |
| `JUR.EXTRANJERO` | `LEG.FOREIGNER` |
| `JUR.NOVECINO` | `LEG.NOT_VECINO` |
| `ORI.NEGRO` | `ORI.NEGRO` |
| `ORI.MULATO` | `ORI.MULATO` |
| `ORI.LORO` | `ORI.LORO` |
| `ORI.BERBERISCO` | `ORI.BERBERISCO` |
| `ORI.TURCO` | `ORI.TURCO` |
| `ORI.INDIGENA` | `ORI.INDIGENOUS` |
| `ORI.CANARIO` | `ORI.CANARIAN` |
| `ORI.ARMENIO` | `ORI.ARMENIAN` |
| `ORI.GRIEGO` | `ORI.GREEK` |
| `ORI.OTRO` | `ORI.OTHER` |
| `OFI.QUINCALLERO` | `OCC.QUINCALLERO` |
| `OFI.CALDERERO` | `OCC.COPPERSMITH` |
| `OFI.HOJALATERO` | `OCC.TINSMITH` |
| `OFI.BUHONERO` | `OCC.PEDLAR` |
| `OFI.TRATANTE` | `OCC.LIVESTOCK_DEALER` |
| `OFI.VERDUGO` | `OCC.EXECUTIONER` |
| `OFI.CURTIDOR` | `OCC.TANNER` |
| `OFI.COMICO` | `OCC.PLAYER` |
| `OFI.PASTOR` | `OCC.SHEPHERD` |
| `OFI.JORNALERO` | `OCC.DAY_LABOURER` |
| `OFI.CRIADO` | `OCC.SERVANT` |
| `OFI.LAVANDERA` | `OCC.LAUNDRESS` |
| `OFI.PARTERA` | `OCC.MIDWIFE` |
| `OFI.CURANDERO` | `OCC.HEALER` |
| `OFI.SALUDADOR` | `OCC.SALUDADOR` |
| `OFI.PROSTITUTA` | `OCC.SEX_SELLER` |
| `OFI.HOSPITALERO` | `OCC.HOSPITAL_KEEPER` |
| `OFI.HERRERO` | `OCC.SMITH` |
| `OFI.SOLDADO` | `OCC.SOLDIER` |
| `MOV.ITINERANTE` | `MOV.ITINERANT` |
| `MOV.VAGABUNDO` | `MOV.VAGRANT` |
| `MOV.MENDIGO` | `MOV.BEGGAR` |
| `MOV.FUGITIVO` | `MOV.FUGITIVE` |
| `SAL.LEPRA` | `HEA.LEPROSY` |
| `SAL.LOCURA` | `HEA.MADNESS` |
| `SAL.DISCAPACIDAD` | `HEA.DISABILITY` |
| `SAL.APESTADO` | `HEA.PLAGUE` |
| `SAL.HOSPITALIZADO` | `HEA.HOSPITALISED` |
| `SAL.BUBAS` | `HEA.BUBAS` |
| `GEN.BEATA` | `GEN.BEATA` |
| `GEN.EMPAREDADA` | `GEN.EMPAREDADA` |
| `GEN.VIUDAPOBRE` | `GEN.POOR_WIDOW` |
| `GEN.SODOMIA` | `GEN.SODOMY` |
| `GEN.BIGAMIA` | `GEN.BIGAMY` |
| `GEN.AMANCEBAMIENTO` | `GEN.CONCUBINAGE` |
| `GEN.ILEGITIMO` | `GEN.ILLEGITIMATE` |
| `GEN.VIOLENTADA` | `GEN.HARMED` |
| `GEN.MONJA` | `GEN.NUN` |
| `DIS.HECHICERIA` | `DIS.SORCERY` |
| `DIS.PROPOSICIONES` | `DIS.PROPOSITIONS` |
| `DIS.BLASFEMIA` | `DIS.BLASPHEMY` |
| `DIS.AGERMANADO` | `DIS.AGERMANADO` |
| `DIS.COMUNERO` | `DIS.COMUNERO` |
| `DIS.BANDOLERO` | `DIS.BANDIT` |
| `DIS.REBELDE` | `DIS.REBEL` |
| `POB.POBRE` | `POV.POOR` |
| `POB.HUERFANO` | `POV.ORPHAN` |

## Codes renamed between version 3 and version 4

| Old | New | Why |
|---|---|---|
| event type `RESISTANCE` | `OWN_ACTION` | "Resistance" is a reading of ours |
| group `GEN.BEATA` | `REL.BEATA` | A religious way of life, not a matter of gender |
| group `GEN.EMPAREDADA` | `REL.EMPAREDADA` | The same |
| axis `GEN`, "Gender, sexuality and family" | "Sexuality, marriage and birth" | Gender is not a kind of marginality |
| `v_group_counts.named_in_period_words` | `named_by_the_period_with_its_word` and `by_the_period_word_not_copied` | Half of them had no word |

New means in `event_impacts.mechanism`: `accuse`, `attack`, `enslave`, `dispossess`, `refuse`, `disaster`. `mark`, `punish` and `insult` are narrower than before.
