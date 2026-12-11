#ESTE ES EL CODIGO DEL SISTEMA DE INVENTARIO.

init python:
    def inventoryUpdate(st):
        if inventory_drag == True:
            for item in inventory_sprites:
                if item.type == item_dragged:
                    item.x = mousepos[0] - item.width / 2
                    item.y = mousepos[1] - item.height / 2
                    item.zorder = 99
            return 0
        return None

    def environmentUpdate(st):
        if environment_drag == True:
            for item in environment_sprites:
                if item.type == item_dragged:
                    item.x = mousepos[0] - item.width / 2
                    item.y = mousepos[1] - item.height / 2
                    item.zorder = 99
            return 0
        return None

    def inventoryEvents(event, x, y, at):
        global mousepos
        global dialogue
        global inventory_drag
        global i_overlap
        i_overlap = False
        global ie_overlap
        ie_overlap = False
        global inventory_size
        global gaseado
        global sepultado
        global tapado
        global ocultado
        global contador_salud
        global agravar
        global caja_derecha
        global colocado
        global activado
        global despertado
        global lo_tengo
        if event.type == renpy.pygame_sdl2.MOUSEBUTTONUP:
            if event.button == 1:
                for item1 in inventory_sprites:
                    if item1.x <= x <= item1.x + item1.width and item1.y <= y <= item1.y + item1.height:
                        inventory_drag = False
                        i_combine = False
                        ie_combine = False
                        for item2 in inventory_sprites:
                            #Si combina dos objetos del inventario.
                            items_overlap = checkItemsOverlap(item1, item2)
                            if items_overlap == True:
                                i_overlap = True
                                if(item1.type == "pilas" or item1.type == "linterna") and (item2.type == "pilas" or item2.type == "linterna"):
                                    i_combine = True
                                    #Con las pilas enciendes la linterna en el inventario.
                                    if item1.type == "pilas":
                                        removeInventoryItem(item1)
                                    else:
                                        removeInventoryItem(item2)

                                    renpy.play("encender.mp3")

                                    linterna_image = Image("Inventory Items/inventory-linterna-lit.png")
                                    t = Transform(child = linterna_image, zoom = 1)
                                    inventory_sprites[inventory_items.index("linterna")].set_child(t)
                                    inventory_sprites[inventory_items.index("linterna")].item_image = linterna_image
                                    inventory_sprites[inventory_items.index("linterna")].state = "lit"
                                    renpy.show_screen("inspectItem", ["linterna"])
                                    characterSay(who = "", what = ["Has encendido la linterna."], inspectItem = True)
                                    inventory_SM.redraw(0)
                                    renpy.restart_interaction()
                                    break

                                elif(item1.type == "potables" or item1.type == "aguapocha") and (item2.type == "potables" or item2.type == "aguapocha"):
                                    i_combine = True
                                    removeInventoryItem(item1)
                                    removeInventoryItem(item2)
                                    addToInventory(["agua"], False)
                                    renpy.show_screen("inspectItem", ["agua"])
                                    characterSay(who = "", what = ["Has potabilizado el agua."], inspectItem = True)
                                    inventory_SM.redraw(0)
                                    renpy.restart_interaction()
                                    break

                                elif item1.type != "comida" and item1.type != "comida2" and item1.type != "agua" and item1.type != "aguapocha" and item1.type != "oxigeno" and item1.type != "oxigeno2" and item1.type != "botiquin" and item1.type != "botiquin2":
                                    item1.x = item1.original_x
                                    item1.y = item1.original_y
                                    item2.x = item1.original_x
                                    item2.y = item1.original_y
                                    repositionInventoryItems()
                                    item1.zorder = 0
                                    characterSay(who = "", what = ["No funcionaría."])
                                    inventory_SM.redraw(0)
                                    renpy.restart_interaction()
                                    break
                            if i_combine == False:
                                #Si combina un objeto del inventario y otro del escenario.
                                for item3 in environment_sprites:
                                    items_overlap = checkItemsOverlap(item1, item3)
                                    if items_overlap == True:
                                        ie_overlap = True
                                        #Para cortar la fuga de gas.
                                        if item1.type == "cinta" and item3.type == "gas":
                                            ie_combine = True
                                            gaseado = False
                                            removeInventoryItem(item1)
                                            removeEnvironmentItem(item3)
                                            characterSay(who = "", what = ["Has cortado la fuga de gas."])
                                            renpy.jump("setupScene3")
                                            inventory_SM.redraw(0)
                                            environment_SM.redraw(0)
                                            break

                                        #Para colocar el traductor en el soporte.
                                        if item1.type == "traductor" and item3.type == "soporteapagado":
                                            ie_combine = True
                                            colocado = True
                                            lo_tengo = False
                                            removeInventoryItem(item1)
                                            removeEnvironmentItem(item3)
                                            characterSay(who = "", what = ["Has colocado el traductor en el soporte."])
                                            #renpy.jump("setupScene3")
                                            inventory_SM.redraw(0)
                                            environment_SM.redraw(0)
                                            renpy.play("colocar.ogg")
                                            break

                                        #Para quitarte el hambre.
                                        elif (item1.type == "comida" or item1.type == "comida2") and item3.type == "hambre":
                                            ie_combine = True
                                            removeInventoryItem(item1)
                                            removeEnvironmentItem(item3)
                                            contador_salud -= 1
                                            characterSay(who = "", what = ["Ya no tenéis hambre."])
                                            inventory_SM.redraw(0)
                                            environment_SM.redraw(0)
                                            renpy.play("comer.mp3")
                                            break

                                        #Para quitarte la sed a que precio.
                                        elif item1.type == "aguapocha" and item3.type == "sed":
                                            ie_combine = True
                                            agravar = True
                                            removeInventoryItem(item1)
                                            removeEnvironmentItem(item3)
                                            if "dolor" not in environment_items_deleted:
                                                contador_salud -= 1
                                            characterSay(who = "", what = ["Ya no tenéis sed, pero sentís maletar físico."])
                                            if "dolor" in environment_items_deleted:
                                                environment_items_deleted.pop(environment_items_deleted.index("dolor"))
                                            inventory_SM.redraw(0)
                                            environment_SM.redraw(0)
                                            renpy.restart_interaction()
                                            renpy.play("beber.mp3")
                                            if renpy.get_screen("scene0"):
                                                renpy.hide_screen("inventory")
                                                renpy.jump("setupScene0")
                                            if renpy.get_screen("scene1"):
                                                renpy.hide_screen("inventory")
                                                renpy.jump("setupScene1")
                                            if renpy.get_screen("scene2"):
                                                renpy.hide_screen("inventory")
                                                renpy.jump("setupScene2")
                                            if renpy.get_screen("scene3"):
                                                renpy.hide_screen("inventory")
                                                renpy.jump("setupScene3")
                                            if renpy.get_screen("scenecoche"):
                                                renpy.hide_screen("inventory")
                                                renpy.jump("setupScenecoche")
                                            break

                                        #Para quitarte la sed bien.
                                        elif item1.type == "agua" and item3.type == "sed":
                                            ie_combine = True
                                            removeInventoryItem(item1)
                                            removeEnvironmentItem(item3)
                                            contador_salud -= 1
                                            characterSay(who = "", what = ["Ya no tenéis sed."])
                                            inventory_SM.redraw(0)
                                            environment_SM.redraw(0)
                                            renpy.play("beber.mp3")
                                            break

                                        #Para recuperar el aire.
                                        elif (item1.type == "oxigeno" or item1.type == "oxigeno2" or item1.type == "oxigenoleon") and item3.type == "aire":
                                            ie_combine = True
                                            removeInventoryItem(item1)
                                            removeEnvironmentItem(item3)
                                            contador_salud -= 1
                                            characterSay(who = "", what = ["Habéis recuperado el aire."])
                                            inventory_SM.redraw(0)
                                            environment_SM.redraw(0)
                                            renpy.play("respirar.ogg")
                                            break

                                        #Para curarte de lo que sea.
                                        elif (item1.type == "botiquin" or item1.type == "botiquin2" or item1.type == "botiquinleon") and item3.type == "dolor":
                                            ie_combine = True
                                            removeInventoryItem(item1)
                                            removeEnvironmentItem(item3)
                                            contador_salud -= 1
                                            characterSay(who = "", what = ["Os habéis recuperado del malestar."])
                                            inventory_SM.redraw(0)
                                            environment_SM.redraw(0)
                                            renpy.play("curar.ogg")
                                            break

                                        #Para romper una roca de la cueva.
                                        elif item1.type == "mazo" and item3.type == "rocas":
                                            ie_combine = True
                                            removeInventoryItem(item1)
                                            removeEnvironmentItem(item3)
                                            characterSay(who = "", what = ["Has revelado una endidura en las rocas.", "Debe ser un mecanismo o algo por el estilo..."])
                                            #renpy.jump("setupScene3")
                                            inventory_SM.redraw(0)
                                            environment_SM.redraw(0)
                                            tapado = False
                                            renpy.play("golpear_rocas.ogg")
                                            break

                                        #Para abrir las rocas de la cueva.
                                        elif item1.type == "calavera" and item3.type == "accesorocoso" and tapado == False:
                                            ie_combine = True
                                            sepultado = False
                                            removeInventoryItem(item1)
                                            removeEnvironmentItem(item3)
                                            characterSay(who = "", what = ["Has abierto la entrada de la cueva."])
                                            #renpy.jump("setupScene3")
                                            inventory_SM.redraw(0)
                                            environment_SM.redraw(0)
                                            renpy.play("abrir_cueva.ogg")
                                            break

                                        #Para que el mazo no interactue con los objetos sepultados.
                                        elif item1.type == "mazo" and item3.type == "traductor" and sepultado == True:
                                            environment_SM.redraw(0)
                                        elif item1.type == "mazo" and item3.type == "accesorocoso" and sepultado == True:
                                            environment_SM.redraw(0)

                                        #Para que la calavera no interactue con los objetos sepultados.
                                        elif item1.type == "calavera" and item3.type == "traductor" and sepultado == True:
                                            inventory_SM.redraw(0)
                                        elif item1.type == "calavera" and item3.type == "accesorocoso" and tapado == True:
                                            inventory_SM.redraw(0)

                                        #Para reventar la fuga de gas.
                                        elif item1.type == "mechero" and item3.type == "gas":
                                            ie_combine = True
                                            removeInventoryItem(item1)
                                            removeEnvironmentItem(item3)
                                            renpy.jump("explosion")
                                            break

                                        #Para abrir la caja con la llave.
                                        elif item1.type == "llave" and item3.type == "caja" and gaseado == False:
                                            if inventory_size < 7:
                                                ie_combine = True
                                                removeInventoryItem(item1)
                                                removeEnvironmentItem(item3)
                                                addToInventory(["suero", "pilas"], False)
                                                renpy.show_screen("inspectItem", ["suero", "pilas"])
                                                characterSay(who = "", what = ["Has abierto la caja."], inspectItem = True)
                                                inventory_SM.redraw(0)
                                                environment_SM.redraw(0)
                                                renpy.restart_interaction()
                                                break
                                            else:
                                                characterSay(who = "", what = ["Tienes el inventario lleno, necesitas un espacio más."])

                                        #Para abrir la caja 2 con la llave o la llave 2.
                                        elif (item1.type == "llave" or item1.type == "llave2") and item3.type == "caja2":
                                            if inventory_size < 7:
                                                ie_combine = True
                                                caja_derecha = True
                                                removeInventoryItem(item1)
                                                removeEnvironmentItem(item3)
                                                addToInventory(["oxigeno2", "potables"], False)
                                                renpy.show_screen("inspectItem", ["oxigeno2", "potables"])
                                                characterSay(who = "", what = ["Has abierto la caja."], inspectItem = True)
                                                inventory_SM.redraw(0)
                                                environment_SM.redraw(0)
                                                renpy.restart_interaction()
                                                break
                                            else:
                                                characterSay(who = "", what = ["Tienes el inventario lleno, necesitas un espacio más."])

                                        #Para abrir la caja 3 con la llave o la llave 2.
                                        elif (item1.type == "llave" or item1.type == "llave2") and item3.type == "caja3":
                                            ie_combine = True
                                            removeInventoryItem(item1)
                                            removeEnvironmentItem(item3)
                                            addToInventory(["botiquin2"], False)
                                            renpy.show_screen("inspectItem", ["botiquin2"])
                                            characterSay(who = "", what = ["Has abierto la caja."], inspectItem = True)
                                            inventory_SM.redraw(0)
                                            environment_SM.redraw(0)
                                            renpy.restart_interaction()
                                            break

                                        #Con las pilas enciendes la linterna en el escenario.
                                        elif item1.type == "pilas" and item3.type == "linterna":
                                            i_combine = True
                                            if item1.type == "pilas":
                                                removeInventoryItem(item1)
                                            else:
                                                removeInventoryItem(item2)

                                            linterna_image = Image("Inventory Items/inventory-linterna-lit.png")
                                            t = Transform(child = linterna_image, zoom = 1)
                                            environment_sprites[environment_items.index("linterna")].set_child(t)
                                            environment_sprites[environment_items.index("linterna")].state = "lit"
                                            addToInventory(["linterna"], True)
                                            inventory_sprites[inventory_items.index("linterna")].item_image = linterna_image
                                            inventory_sprites[inventory_items.index("linterna")].state = "lit"
                                            renpy.show_screen("inspectItem", ["linterna"])
                                            characterSay(who = "", what = ["Has encendido la linterna."], inspectItem = True)
                                            inventory_SM.redraw(0)
                                            renpy.restart_interaction()
                                            break

                                        #Para leer la inscripcion del inicio.
                                        elif item1.type == "traductor" and item3.type == "inscripcioninicio":
                                            ie_combine = True
                                            characterSay(who = "Traductor", what = ["Los sacrificios del pasado se plasman en este legado.", "Testigos mudos de aquellos que ansiaron tu paso en este mundo ajeno."])
                                            repositionInventoryItems()
                                            inventory_SM.redraw(0)
                                            break

                                        #Para leer la inscripcion de la entrada al Nexo.
                                        elif item1.type == "traductor" and item3.type == "inscripcionentrada":
                                            ie_combine = True
                                            characterSay(who = "Traductor", what = ["Una elección, una separación, donde el pasado queda inaccesible."])
                                            repositionInventoryItems()
                                            inventory_SM.redraw(0)
                                            break

                                        #Para leer la inscripcion de la izquierda en El Nexo.
                                        elif item1.type == "traductor" and item3.type == "inscripcioncircularizq":
                                            ie_combine = True
                                            characterSay(who = "Traductor", what = ["La luz del conocimiento revela el sendero oculto hacia la unidad."])
                                            repositionInventoryItems()
                                            inventory_SM.redraw(0)
                                            break

                                        #Para leer la inscripcion de la derecha en El Nexo.
                                        elif item1.type == "traductor" and item3.type == "inscripcioncircularder":
                                            ie_combine = True
                                            characterSay(who = "Traductor", what = ["En la convergencia de las eras, la ofrenda despierta el enlace etéreo."])
                                            repositionInventoryItems()
                                            inventory_SM.redraw(0)
                                            break

                                        #Para iluminar el maletero.
                                        elif item1.type == "linterna" and item3.type == "maleterodark" and inventory_sprites[inventory_items.index("linterna")].state == "lit":
                                            ocultado = False
                                            removeEnvironmentItem(item3)
                                            ie_combine = True
                                            item1.x = item1.original_x
                                            item1.y = item1.original_y
                                            item1.zorder = 0
                                            repositionInventoryItems()
                                            inventory_SM.redraw(0)
                                            renpy.restart_interaction()
                                            characterSay(who = "", what = ["Has alumbrado el maletero."])
                                            renpy.hide_screen("inventory")
                                            renpy.play("alumbrar.mp3")
                                            renpy.jump("setupScenecoche")
                                            break

                                        #Para iluminar el maletero.
                                        elif item1.type == "linterna" and item3.type == "llave2" and inventory_sprites[inventory_items.index("linterna")].state == "lit":
                                            ie_combine = True

                                        #Para iluminar la pared del fondo de la sala de la izquierda del nexo.
                                        elif item1.type == "linterna" and item3.type == "zonaoscura" and inventory_sprites[inventory_items.index("linterna")].state == "lit":
                                            ie_combine = True
                                            item1.x = item1.original_x
                                            item1.y = item1.original_y
                                            item1.zorder = 0
                                            repositionInventoryItems()
                                            inventory_SM.redraw(0)
                                            renpy.restart_interaction()
                                            characterSay(who = "", what = ["Has alumbrado la pared."])
                                            renpy.hide_screen("inventory")
                                            renpy.hide_screen("UI")
                                            renpy.play("alumbrar.mp3")
                                            renpy.jump("setupSceneoscuridad")
                                            break

                                        #Para activar el artefacto.
                                        if item1.type == "sangre" and item3.type == "artefacto":
                                            ie_combine = True
                                            activado = True
                                            removeInventoryItem(item1)
                                            characterSay(who = "", what = ["Has activado el artefacto."])
                                            inventory_SM.redraw(0)
                                            environment_SM.redraw(0)
                                            renpy.play("epic_hit.ogg")
                                            renpy.music.stop()
                                            renpy.jump("setupScenesalacentral")
                                            break

                                        #Para revivir a la Yennefer.
                                        if item1.type == "suero" and item3.type == "cadaver":
                                            ie_combine = True
                                            removeInventoryItem(item1)
                                            inventory_SM.redraw(0)
                                            environment_SM.redraw(0)
                                            despertado = True
                                            renpy.play("sonidos/inyeccion.mp3")
                                            renpy.jump("hablar_cadaver")
                                            break

                                        #Para eliminar cualquier objeto.
                                        elif item3.type == "papelera":
                                            i_combine = True
                                            if item1.type == "traductor":
                                                lo_tengo = False
                                            removeInventoryItem(item = item1)
                                            #inventory_SM.redraw(0)
                                            renpy.restart_interaction()
                                            renpy.play("put_item.mp3")
                                            break

                                        #Todas las demas interacciones (te dice que no se puede).
                                        elif item3.type != "hambre" and item3.type != "sed" and item3.type != "aire" and item3.type != "traductor" and item3.type != "llave" and item3.type != "comida2" and item3.type != "llave2" and item3.type != "alertahambre" and item3.type != "alertased" and item3.type != "alertaaire" and item3.type != "alertadolor" and item1.type != "comida" and item1.type != "comida2" and item1.type != "agua" and item1.type != "aguapocha" and item1.type != "oxigeno" and item1.type != "oxigeno2" and item1.type != "botiquin" and item1.type != "botiquin2" and item1.type != "llave2" and item1.type != "oxigenoleon" and item1.type != "botiquinleon" and item3.type != "soporteencendido" and item1.type != "mazo":
                                            item1.x = item1.original_x
                                            item1.y = item1.original_y
                                            item1.zorder = 0
                                            repositionInventoryItems()
                                            inventory_SM.redraw(0)
                                            renpy.restart_interaction()
                                            characterSay(who = "", what = ["No funcionaría."])
                                            break

                        if i_combine == False and ie_combine == False:
                            item1.x = item1.original_x
                            item1.y = item1.original_y
                            item1.zorder = 0
                            repositionInventoryItems()
        if event.type == renpy.pygame_sdl2.MOUSEMOTION:
            mousepos = (x, y)
            if inventory_drag == False:
                for item in inventory_sprites:
                    if item.x <= x <= item.x + item.width and item.y <= y <= item.y + item.height:
                        renpy.show_screen("inventoryItemMenu", item = item)
                        renpy.restart_interaction()
                        break
                    else:
                        renpy.hide_screen("inventoryItemMenu")
                        renpy.restart_interaction()

    #Aqui se define lo que pasa cuando interactuas con los objetos del entorno.
    def environmentEvents(event, x, y, at):
        global mousepos
        global environment_drag
        global i_overlap
        global ie_overlap
        global colocado
        global cont_aciertos
        global cont_pulsados
        global abierto
        global despertado
        global lo_tengo
        #Si pasas el raton por encima...
        if event.type == renpy.pygame_sdl2.MOUSEMOTION:
            mousepos = (x, y)
            for item in environment_sprites:
                if item.x <= x <= item.x + item.width and item.y <= y <= item.y + item.height:
                    t = Transform(child =item.hover_image, zoom = 1)
                    item.set_child(t)
                    environment_SM.redraw(0)
                else:
                    t = Transform(child = item.idle_image, zoom = 1)
                    item.set_child(t)
                    environment_SM.redraw(0)
        #Si clicas en el objeto...
        elif event.type == renpy.pygame_sdl2.MOUSEBUTTONUP:
            if event.button == 1:
                for item in environment_sprites:
                        if item.x <= x <= item.x + item.width and item.y <= y <= item.y + item.height:
                            if item.type == "calavera":
                                if i_overlap == False and ie_overlap == False:
                                    addToInventory(["calavera"], False) #Si clicas en la calavera, se anade al inventario.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "gas":
                                if i_overlap == False and ie_overlap == False:
                                    characterSay(who = "", what = ["Hay una fuga de gas que no te deja ver.", "Tal vez puedas arreglarla."]) #Si clicas en la fuga de gas, te dice que no ves nada.
                                    break
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "rocas":
                                if i_overlap == False and ie_overlap == False and inventory_drag == False:
                                    characterSay(who = "", what = ["Emana luz del interior de la cueva, pero unas rocas bloquean la entrada.", "Podríamos intentar acceder."]) #Si clicas en las rocas, te dice que esta tapao.
                                    break
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "accesorocoso":
                                if i_overlap == False and ie_overlap == False and tapado == False:
                                    characterSay(who = "", what = ["Has revelado una hendidura en las rocas.", "Debe ser un mecanismo o algo por el estilo..."])
                                    break
                                elif tapado == False:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "linterna":
                                if i_overlap == False and ie_overlap == False:
                                    addToInventory(["linterna"], False) #Si clicas en la linterna se anade al inventario.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "caja":
                                if i_overlap == False and ie_overlap == False:
                                    characterSay(who = "", what = ["Necesita una llave para abrirse."]) #Si clicas en la caja, el Javito te habla.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "brujula":
                                if i_overlap == False and ie_overlap == False:
                                    addToInventory(["brujula"], False) #Si clicas en la brujula, se anade al inventario.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "llave":
                                if i_overlap == False and ie_overlap == False:
                                    addToInventory(["llave"], False) #Si clicas en la llave, se anade al inventario.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "mechero":
                                if i_overlap == False and ie_overlap == False:
                                    addToInventory(["mechero"], False) #Si clicas en el mechero, se anade al inventario.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "cinta":
                                if i_overlap == False and ie_overlap == False:
                                    addToInventory(["cinta"], False) #Si clicas en la cinta, se anade al inventario.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "barajapoker":
                                if i_overlap == False and ie_overlap == False:
                                    addToInventory(["barajapoker"], False) #Si clicas en la baraja, se anade al inventario.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "comida":
                                if i_overlap == False and ie_overlap == False:
                                    addToInventory(["comida"], False) #Si clicas en la comida, se anade al inventario.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "aguapocha":
                                if i_overlap == False and ie_overlap == False:
                                    addToInventory(["aguapocha"], False) #Si clicas en el agua pocha, se anade al inventario.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "oxigeno":
                                if i_overlap == False and ie_overlap == False:
                                    addToInventory(["oxigeno"], False) #Si clicas en el oxigeno, se anade al inventario.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "botiquin":
                                if i_overlap == False and ie_overlap == False and gaseado == False:
                                    addToInventory(["botiquin"], False) #Si clicas en el botiquin, se anade al inventario.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "traductor":
                                if i_overlap == False and ie_overlap == False and sepultado == False:
                                    lo_tengo = True
                                    addToInventory(["traductor"], False) #Si clicas en el traductor, se anade al inventario.
                                elif sepultado == False:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "mazo":
                                if i_overlap == False and ie_overlap == False:
                                    addToInventory(["mazo"], False) #Si clicas en el mazo, se anade al inventario.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "inscripcioninicio":
                                if i_overlap == False and ie_overlap == False:
                                    characterSay(who = "", what = ["Una inscripcion en un idioma que no conoces."]) #Si clicas en la inscripcion, te dice que no entiendes na.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "maleterodark":
                                if i_overlap == False and ie_overlap == False:
                                    characterSay(who = "", what = ["El maletero está demasiado oscuro."]) #Si clicas en el maletero, te dice que no ves na.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "comida2":
                                if i_overlap == False and ie_overlap == False and ocultado == False:
                                    addToInventory(["comida2"], False) #Si clicas en la comida 2, se anade al inventario.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "llave2":
                                if i_overlap == False and ie_overlap == False and ocultado == False:
                                    addToInventory(["llave2"], False) #Si clicas en la llave 2, se anade al inventario.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "caja2":
                                if i_overlap == False and ie_overlap == False:
                                    characterSay(who = "", what = ["Necesita una llave para abrirse."]) #Si clicas en la caja 2, te dice que necesitas llave.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "caja3":
                                if i_overlap == False and ie_overlap == False:
                                    characterSay(who = "", what = ["Necesita una llave para abrirse."]) #Si clicas en la caja 3, te dice que necesitas llave.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "botiquinleon":
                                if i_overlap == False and ie_overlap == False:
                                    addToInventory(["botiquinleon"], False) #Si clicas en el botiquin del leon, se anade al inventario.
                                    for el_oxigeno in environment_sprites:
                                        if el_oxigeno.type == "oxigenoleon":
                                            removeEnvironmentItem(el_oxigeno) #Y elimina el oxigeno del otro leon.
                                    characterSay(who = "", what = ["Se ha cerrado la boca de las estatuas."])
                            elif item.type == "oxigenoleon":
                                if i_overlap == False and ie_overlap == False:
                                    addToInventory(["oxigenoleon"], False) #Si clicas en el oxigeno del leon, se anade al inventario.
                                    for el_botiquin in environment_sprites:
                                        if el_botiquin.type == "botiquinleon":
                                            removeEnvironmentItem(el_botiquin) #Y elimina el botiquin del otro leon.
                                    characterSay(who = "", what = ["Se ha cerrado la boca de las estatuas."])
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "inscripcionentrada" or item.type == "inscripcioncircularder" or item.type == "inscripcioncircularizq":
                                if i_overlap == False and ie_overlap == False:
                                    characterSay(who = "", what = ["Una inscripción en un idioma que no conoces."]) #Si clicas en la inscripcion de la entrada, te dice que no entiendes nada.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "artefacto":
                                if i_overlap == False and ie_overlap == False:
                                    characterSay(who = "", what = ["?????????"]) #Si clicas en el artefacto, los protagonistas estan confusos.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "zonaoscura":
                                if i_overlap == False and ie_overlap == False:
                                    characterSay(who = "", what = ["No se distingue la pared del fondo."]) #Si clicas en la pared del fondo, te dice que no se ve na.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "artefactovitrina":
                                if i_overlap == False and ie_overlap == False:
                                    characterSay(who = "", what = ["Está blindado."]) #Si clicas en la vitrina del artefacto, te dice que esta tancat.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "soporteapagado":
                                if i_overlap == False and ie_overlap == False:
                                    characterSay(who = "", what = ["Es un soporte dotado de algún tipo de tecnología.", "Tal vez algo lo active."]) #Si clicas en el soporte del traductor apagado, te dice que es un soporte.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "soporteencendido":
                                if i_overlap == False and ie_overlap == False and colocado == True:
                                    if abierto == False:
                                        renpy.jump("setupScenepantalla") #Si clicas en el soporte del traductor encendido, procedes a hacer el minijuego.
                                    else:
                                        characterSay(who = "Traductor", what = ["Has introducido la secuencia correcta."])
                            elif item.type == "iconohumano":
                                if cont_aciertos == 3:
                                    cont_pulsados += 1
                                    cont_aciertos += 1
                                    removeEnvironmentItem(item) #Si clicas en el icono del humano, se desactiva.
                                    renpy.play("pulsar.mp3")
                                    renpy.jump("setupScenepantalla")
                                elif cont_pulsados < 5:
                                    cont_pulsados += 1
                                    removeEnvironmentItem(item)
                                    renpy.play("pulsar.mp3")
                                    renpy.jump("setupScenepantalla")
                            elif item.type == "iconoojo":
                                if cont_aciertos == 4:
                                    cont_pulsados += 1
                                    cont_aciertos += 1
                                    removeEnvironmentItem(item) #Si clicas en el icono del ojo, se desactiva.
                                    renpy.play("pulsar.mp3")
                                    renpy.jump("setupScenepantalla")
                                elif cont_aciertos < 5:
                                    cont_pulsados += 1
                                    removeEnvironmentItem(item)
                                    renpy.play("pulsar.mp3")
                                    renpy.jump("setupScenepantalla")
                            elif item.type == "iconotarro":
                                if cont_aciertos == 1:
                                    cont_pulsados += 1
                                    cont_aciertos += 1
                                    removeEnvironmentItem(item) #Si clicas en el icono del tarro, se desactiva.
                                    renpy.play("pulsar.mp3")
                                    renpy.jump("setupScenepantalla")
                                elif cont_aciertos < 5:
                                    cont_pulsados += 1
                                    removeEnvironmentItem(item)
                                    renpy.play("pulsar.mp3")
                                    renpy.jump("setupScenepantalla")
                            elif item.type == "iconoportal":
                                if cont_aciertos == 2:
                                    cont_pulsados += 1
                                    cont_aciertos += 1
                                    removeEnvironmentItem(item) #Si clicas en el icono del portal, se desactiva.
                                    renpy.play("pulsar.mp3")
                                    renpy.jump("setupScenepantalla")
                                elif cont_aciertos < 5:
                                    cont_pulsados += 1
                                    removeEnvironmentItem(item)
                                    renpy.play("pulsar.mp3")
                                    renpy.jump("setupScenepantalla")
                            elif item.type == "iconoartefacto":
                                if cont_aciertos == 0:
                                    cont_pulsados += 1
                                    cont_aciertos += 1
                                    removeEnvironmentItem(item) #Si clicas en el icono del artefacto, se desactiva.
                                    renpy.play("pulsar.mp3")
                                    renpy.jump("setupScenepantalla")
                                elif cont_aciertos < 5:
                                    cont_pulsados += 1
                                    removeEnvironmentItem(item)
                                    renpy.play("pulsar.mp3")
                                    renpy.jump("setupScenepantalla")
                            elif item.type == "cadaver":
                                if i_overlap == False and ie_overlap == False:
                                    if despertado == False:
                                        characterSay(who = "Yennefer", what = ["¡¡¡!!!", "¡¿Quién es?! ¡¿Está muerto?!"]) #Si clicas en el cadaver, la Yennefer se raya.
                                    else:
                                        characterSay(who = "Yennefer", what = ["Deberíamos dejar que descanse en paz."])
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "sangre":
                                if i_overlap == False and ie_overlap == False:                                
                                    if lo_tengo == False and colocado == False:
                                        contador_acciones += 1
                                    addToInventory(["sangre"], False) #Si clicas en la sangre de uno de los del otro lado, se te anade al inventario.
                                else:
                                    i_overlap = False
                                    ie_overlap = False
                            elif item.type == "artefactoactivao":
                                if i_overlap == False and ie_overlap == False:
                                    renpy.jump("antes_del_final") #Si clicas en el artefacto activado, llegas a uno de los dos finales.
                                else:
                                    i_overlap = False
                                    ie_overlap = False

    def startDrag(item):
        global inventory_drag
        global environment_drag
        global item_dragged
        inventory_drag = True
        environment_drag = True
        item_dragged = item.type
        inventory_SM.redraw(0)
        environment_SM.redraw(0)

    def checkItemsOverlap(item1, item2):
        if abs((item1.x + item1.width / 2) - (item2.x + item2.width / 2)) * 2 < item1. width + item2.width and abs((item1.y + item1.height / 2) - (item2.y + item2.height / 2)) * 2 < item1. height + item2.height and item1.type != item2.type:
            return True
        else:
            return False

    #Esto es para definir quien habla y que dice. No entiendo su funcionamiento.
    def characterSay(who, what, inspectItem = False, jump_to = None):
        if isinstance(what, str):
            renpy.call_screen("characterSay", who = who, what = what, jump_to = jump_to)
        elif isinstance(what, list):
            global dialogue
            dialogue = {"who" : who, "what" : what}
            if inspectItem == False:
                renpy.show_screen("characterSay", jump_to = jump_to)
                renpy.restart_interaction()

    #Esto es para acomodar los objetos en el inventario correctamente. No se como funciona.
    def repositionInventoryItems():
        for i, item in enumerate(inventory_sprites):
            if i == 0:
                item.x = inventory_first_slot_x
                inventory_sprites[-1].original_x = item.x
                inventory_sprites[-1].original_y = 857
                inventory_sprites[-1].y = 857
            else:
                item.x = (inventory_first_slot_x + inventory_slot_size[0] * i) + (inventory_slot_padding * i)
                inventory_sprites[-1].original_x = item.x
                inventory_sprites[-1].original_y = 857
                inventory_sprites[-1].y = 857

    #Funcion que anyade un objeto al inventario.
    def addToInventory(items, encendido):
        global inventory_size
        if inventory_size == 7:
            repositionInventoryItems()
            characterSay(who = "", what = ["Tienes el inventario lleno."])
        else:
            for item in items:
                inventory_items.append(item)
                if item == "linterna":
                    if encendido == True:
                        item_image = Image("Inventory Items/inventory-linterna-lit.png")
                    else:
                        item_image = Image("Inventory Items/inventory-linterna-unlit.png")
                else:
                    item_image = Image("Inventory Items/inventory-{}.png".format(item))

                t = Transform(child = item_image, zoom = 1)
                inventory_sprites.append(inventory_SM.create(t))
                inventory_sprites[-1].width = inventory_slot_size[0]
                inventory_sprites[-1].height = inventory_slot_size[1]
                inventory_sprites[-1].type = item
                inventory_sprites[-1].item_image = item_image
                inventory_sprites[-1].y = 857
                inventory_sprites[-1].original_y = 857 #La Y de los objetos que van al inventario.
                inventory_sprites[-1].original_x = 0
                inventory_sprites[-1].visible = True
                inventory_size = inventory_size + 1

                if item == "linterna":
                    inventory_sprites[-1].state = "unlit"
                else:
                    inventory_sprites[-1].state = "default"

                for envitem in environment_sprites:
                    if envitem.type == item:
                        removeEnvironmentItem(item = envitem)
                        break

                repositionInventoryItems()

                inventory_SM.redraw(0)
                environment_SM.redraw(0)
                renpy.restart_interaction()

                if item != "suero" and item != "pilas" and item != "oxigeno2" and item != "botiquin2" and item != "potables" and item != "agua" and item != "oxigenoleon" and item != "botiquinleon":
                    renpy.play("grab_item.ogg")
                elif item == "suero" or item == "botiquin2" or item == "potables":
                    renpy.play("abrir_caja.ogg")
                elif item == "agua":
                    renpy.play("echar_al_agua.mp3")
                elif item == "oxigenoleon" or item == "botiquinleon":
                    renpy.play("cerrar_metal.mp3")

    def removeEnvironmentItem(item):
        if item.type == "hambre" and "alertahambre" in environment_items:
            environment_items_deleted.append("alertahambre")
            for alert in environment_sprites:
                if alert.type == "alertahambre":
                    environment_sprites.pop(environment_sprites.index(alert))
                    alert.destroy()
            environment_items.pop(environment_items.index("alertahambre"))

        if item.type == "sed" and "alertased" in environment_items:
            environment_items_deleted.append("alertased")
            for alert in environment_sprites:
                if alert.type == "alertased":
                    environment_sprites.pop(environment_sprites.index(alert))
                    alert.destroy()
            environment_items.pop(environment_items.index("alertased"))

        if item.type == "aire" and "alertaaire" in environment_items:
            environment_items_deleted.append("alertaaire")
            for alert in environment_sprites:
                if alert.type == "alertaaire":
                    environment_sprites.pop(environment_sprites.index(alert))
                    alert.destroy()
            environment_items.pop(environment_items.index("alertaaire"))

        if item.type == "dolor" and "alertadolor" in environment_items:
            environment_items_deleted.append("alertadolor")
            for alert in environment_sprites:
                if alert.type == "alertadolor":
                    environment_sprites.pop(environment_sprites.index(alert))
                    alert.destroy()
            environment_items.pop(environment_items.index("alertadolor"))

        item.destroy()
        environment_items_deleted.append(item.type)
        environment_sprites.pop(environment_sprites.index(item))
        environment_items.pop(environment_items.index(item.type))

    def removeInventoryItem(item):
        global inventory_size
        item.destroy()
        if item in inventory_sprites:
            inventory_sprites.pop(inventory_sprites.index(item))
        if item.type in inventory_items:
            inventory_items.pop(inventory_items.index(item.type))
        repositionInventoryItems()
        inventory_SM.redraw(0)
        renpy.restart_interaction()
        inventory_size = inventory_size - 1

    def inventoryArrows(button):
        pass

    def removeFromSet(items, item):
        pass


#Esto de UI no se que es
screen UI:
    zorder 1
    image "UI/inventory-icon-bg.png" xpos -0.07 ypos 0.73
    imagebutton auto "UI/inventory-icon-%s.png" action If(renpy.get_screen("inventory") == None, true = Show("inventory"), false = Hide("inventory")) xpos 0.0005 ypos 0.765

#Pa que se muestre el inventario.
screen inventory:
    image "UI/inventory-bg.png" xpos 0.115 ypos 0.73
    image "UI/inventory-slots.png" xpos 0.1486 ypos 0.795

    add inventory_SM

screen inventoryItemMenu(item):
    zorder 7
    frame:
        xysize(inventory_slot_size[0], inventory_slot_size[1])
        background "#FFFFFF30"
        xpos item.x
        ypos item.y
        imagebutton auto "UI/view-inventory-item-%s.png" align (0.0, 0.5) action [Show("inspectItem", items = [item.type]), Hide("inventoryItemMenu")]
        imagebutton auto "UI/use-inventory-item-%s.png" align (1.0, 0.5) action [Function(startDrag, item = item), Hide("inventoryItemMenu")]

screen inspectItem(items):
    modal True
    zorder 4
    button:
        xfill True
        yfill True
        action If(len(items) > 1, true = RemoveFromSet(items, items[0]), false = [Hide("inspectItem"), If(len(dialogue) > 0, true = Show("characterSay"), false = NullAction())])
        image "Items Pop Up/items-pop-up-bg.png" align (0.5, 0.5)

        python:
            item_name = ""
            for name in inventory_item_names:
                temp_name = name.replace(" ", "-")
                if temp_name.lower() == items[0]:
                    item_name = name

            #Texto que aparece cuando inspeccionas la cinta.
            if items[0] == "cinta":
                texto_cinta1 = "Cinta aislante"
            #Texto que aparece cuando inspeccionas el oxigeno.
            elif items[0] == "oxigeno":
                texto_oxigeno1 = "Bombona de oxígeno"
            #Texto que aparece cuando inspeccionas el oxigeno 2.
            elif items[0] == "oxigeno2":
                texto_oxigeno2 = "Bombona de oxígeno"
            #Texto que aparece cuando inspeccionas el oxigeno del leon.
            elif items[0] == "oxigenoleon":
                texto_oxigenoleon = "Bombona de oxígeno"
            #Texto que aparece cuando inspeccionas el botiquin.
            elif items[0] == "botiquin":
                texto_botiquin1 = "Botiquín"
            #Texto que aparece cuando inspeccionas el botiquin 2.
            elif items[0] == "botiquin2":
                texto_botiquin2 = "Botiquín"
            #Texto que aparece cuando inspeccionas el botiquin del leon.
            elif items[0] == "botiquinleon":
                texto_botiquinleon = "Botiquín"
            #Texto que aparece cuando inspeccionas el suero.
            elif items[0] == "suero":
                texto_suero1 = "Suero de Reactivación Temporal"
            #Texto que aparece cuando inspeccionas la baraja.
            elif items[0] == "barajapoker":
                texto_baraja1 = "Baraja de cartas"
            #Texto que aparece cuando inspeccionas el agua pocha.
            elif items[0] == "aguapocha":
                texto_aguapocha1 = "Agua en mal estado"
            #Texto que aparece cuando inspeccionas la comida 2.
            elif items[0] == "comida2":
                texto_comida2 = "Comida"
            #Texto que aparece cuando inspeccionas la llave 2.
            elif items[0] == "llave2":
                texto_llave2 = "LLave"
            #Texto que aparece cuando inspeccionas las pastillas potabilizadoras.
            elif items[0] == "potables":
                texto_potables1 = "Pastillas potabilizadoras"
            #Texto que aparece cuando inspeccionas el agua.
            elif items[0] == "agua":
                texto_agua1 = "Agua"
            #Texto que aparece cuando inspeccionas la sangre de uno de los del otro lado.
            elif items[0] == "sangre":
                texto_sangre1 = "Muestra de... sangre?"

        text "{}".format(item_name) size 50 align (0.5, 0.15)
        #Alineacion del texto de la cinta.
        if items[0] == "cinta":
            text "{}".format(texto_cinta1) size 50 align (0.5, 0.15)
        #Alineacion del texto del oxigeno.
        elif items[0] == "oxigeno":
            text "{}".format(texto_oxigeno1) size 50 align (0.5, 0.15)
        #Alineacion del texto del oxigeno 2.
        elif items[0] == "oxigeno2":
            text "{}".format(texto_oxigeno2) size 50 align (0.5, 0.15)
        #Alineacion del texto del oxigeno del leon.
        elif items[0] == "oxigenoleon":
            text "{}".format(texto_oxigenoleon) size 50 align (0.5, 0.15)
        #Alineacion del texto del botiquin.
        elif items[0] == "botiquin":
            text "{}".format(texto_botiquin1) size 50 align (0.5, 0.15)
        #Alineacion del texto del botiquin 2.
        elif items[0] == "botiquin2":
            text "{}".format(texto_botiquin2) size 50 align (0.5, 0.15)
        #Alineacion del texto del botiquin del leon.
        elif items[0] == "botiquinleon":
            text "{}".format(texto_botiquinleon) size 50 align (0.5, 0.15)
        #Alineacion del texto del suero.
        elif items[0] == "suero":
            text "{}".format(texto_suero1) size 50 align (0.5, 0.15)
        #Alineacion del texto de la baraja.
        elif items[0] == "barajapoker":
            text "{}".format(texto_baraja1) size 50 align (0.5, 0.15)
        #Alineacion del texto del agua pocha.
        elif items[0] == "aguapocha":
            text "{}".format(texto_aguapocha1) size 50 align (0.5, 0.15)
        #Alineacion del texto de la comida 2.
        elif items[0] == "comida2":
            text "{}".format(texto_comida2) size 50 align (0.5, 0.15)
        #Alineacion del texto de la llave 2.
        elif items[0] == "llave2":
            text "{}".format(texto_llave2) size 50 align (0.5, 0.15)
        #Alineacion del texto de las pastillas potabilizadoras.
        elif items[0] == "potables":
            text "{}".format(texto_potables1) size 50 align (0.5, 0.15)
        #Alineacion del texto del agua.
        elif items[0] == "agua":
            text "{}".format(texto_agua1) size 50 align (0.5, 0.15)
        #Alineacion del texto de la sangre de uno de los del otro lado.
        elif items[0] == "sangre":
            text "{}".format(texto_sangre1) size 50 align (0.5, 0.15)

        if items[0] == "linterna":
            if "linterna" in inventory_items: 
                $linterna_state = inventory_sprites[inventory_items.index("linterna")].state
                image "Items Pop Up/{}-{}-pop-up.png".format("linterna", linterna_state) align (0.5, 0.45)
            else:
                $linterna_state = environment_sprites[environment_items.index("linterna")].state
                image "Items Pop Up/{}-{}-pop-up.png".format("linterna", linterna_state) align (0.5, 0.45)
        else:
            image "Items Pop Up/{}-pop-up.png".format(items[0]) align (0.5, 0.45)

#Esto es para que aparezcan los textos de los personajes. No se como funciona. Mejor no tocarlo.
screen characterSay(who = None, what = None, jump_to = None):
    modal True
    zorder 6
    style_prefix "say"

    window:
        id "window"
        window:
            padding (20, 20)
            id "namebox"
            style "namebox"
            if who is not None:
                text who id "who"
            else:
                text dialogue["who"]

        if what is not None:
            text what id "what" xpos 0.25 ypos 0.4 xanchor 0.0
        else:
            text dialogue["what"][0] xpos 0.25 ypos 0.4 xanchor 0.0

    button:
        xfill True
        yfill True
        if what is None:
            action If(len(dialogue["what"]) > 1, true = RemoveFromSet(dialogue["what"], dialogue["what"][0]), false = [Hide("characterSay"), SetVariable("dialogue", {}), If(jump_to is not None, true = Jump("{}".format(jump_to)), false = NullAction())])
        else:
            action [Return(True), If(jump_to is not None, true = Jump("{}".format(jump_to)), false = NullAction())]


    ## Si hay una imagen lateral, la muestra encima del texto. No la muestra en
    ## la variante de teléfono - no hay lugar.
    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0

screen ES:
    image "ES/salud-icons-bg.png" xpos -0.0287 ypos 0

screen scene0:
    add environment_SM
    #add inventory_SM
    #Para cambiar de escena.
    button:
        background "#FFFFFF"
        padding(25, 10)
        align(0.3, 0.3)
        action [Hide("inventory"), Jump("setupScene1")]
        text "Revisar la mesa" color "#000000" size 18

    button:
        background "#FFFFFF"
        padding(25, 10)
        align(0.5, 0.3)
        action [Hide("inventory"), Jump("setupScene2")]
        text "Revisar la estantería" color "#000000" size 18

    button:
        background "#FFFFFF"
        padding(25, 10)
        align(0.7, 0.3)
        action [Hide("inventory"), Jump("setupScene3")]
        text "Revisar el pasillo" color "#000000" size 18

    button:
        background "#FFFFFF"
        padding(25, 10)
        align(0.5, 0.76)
        action [Hide("inventory"), If(contador_salud >= 3, true = Jump("setupScenemuertemuchos"), false = Jump("camino_tormenta"))]
        text "Tengo todo lo que necesito" color "#000000" size 18

screen scene1:
    add environment_SM
    #add inventory_SM
    #Para cambiar a otra escena.
    imagebutton auto "UI/arrow-back-%s.png":
        xalign 0.01
        yalign 0.49
        action [Hide("inventory"), Jump("setupScene0")]

screen scene2:
    add environment_SM
    #add inventory_SM
    #Para cambiar a otra escena.
    imagebutton auto "UI/arrow-back-%s.png":
        xalign 0.01
        yalign 0.49
        action [Hide("inventory"), Jump("setupScene0")]

screen scene3:
    add environment_SM
    #add inventory_SM
    #Para cambiar a otra escena.
    imagebutton auto "UI/arrow-back-%s.png":
        xalign 0.01
        yalign 0.49
        action [Hide("inventory"), Jump("setupScene0")]

screen scenecueva:
    add environment_SM
    #add inventory_SM
    #Para cambiar a otra escena.
    button:
        background "#FFFFFF"
        padding(25, 10)
        align(0.5, 0.76)
        action [Hide("inventory"), If(contador_salud >= 3, true = Jump("setupScenemuertemuchos"), false = If(sepultado, true = Jump("pre_nexo_nada"), false = Jump("pre_nexo2")))]
        text "Continuar el trayecto" color "#000000" size 18

screen scenecoche:
    add environment_SM
    #add inventory_SM
    #Para cambiar a otra escena.
    button:
        background "#FFFFFF"
        padding(25, 10)
        align(0.5, 0.76)
        action [Hide("inventory"), If(contador_salud >= 3, true = Jump("setupScenemuertemuchos"), false = Jump("camino_cueva"))]
        text "Continuar el trayecto" color "#000000" size 18

screen sceneentrada:
    add environment_SM
    #add inventory_SM
    #Para cambiar a otra escena.
    button:
        background "#FFFFFF"
        padding(25, 10)
        align(0.5, 0.76)
        action [Hide("inventory"), If(contador_salud >= 3, true = Jump("setupScenemuertemuchos"), false = Jump("antes_de_entrar"))]
        text "Entrar al Nexo" color "#000000" size 18

screen scenesalacentral:
    add environment_SM
    #add inventory_SM
    #Para cambiar a otra escena.
    button:
        background "#FFFFFF"
        padding(25, 10)
        align(0.08, 0.4)
        action [Hide("inventory"), Jump("setupScenesalaizquierda")]
        text "Sala de la izquierda" color "#000000" size 18
    button:
        background "#FFFFFF"
        padding(25, 10)
        align(0.8, 0.4)
        action [Hide("inventory"), Jump("setupScenesaladerecha")]
        text "Sala de la derecha" color "#000000" size 18

screen scenesalaizquierda:
    add environment_SM
    #add inventory_SM
    #Para cambiar a otra escena.
    imagebutton auto "UI/arrow-back-%s.png":
        xalign 0.01
        yalign 0.49
        action [Hide("inventory"), Jump("setupScenesalacentral")]

screen scenesaladerecha:
    add environment_SM
    #add inventory_SM
    #Para cambiar a otra escena.
    imagebutton auto "UI/arrow-back-%s.png":
        xalign 0.01
        yalign 0.49
        action [Hide("inventory"), Jump("setupScenesalacentral")]

screen sceneoscuridad:
    add environment_SM
    #add inventory_SM
    #Para cambiar a otra escena.
    imagebutton auto "UI/arrow-back-%s.png":
        xalign 0.01
        yalign 0.49
        action [Hide("inventory"), Jump("setupScenesalaizquierda")]

screen scenepantalla:
    add environment_SM
    #add inventory_SM


#Setup de la escena 0, el laboratorio.
label setupScene0:
    show screen UI
    show screen ES

    stop sound #Para el sonido que haya.
    $environment_items = ["papelera", "hambre", "sed", "aire", "dolor"]

    python:
        for item in environment_sprites:
            item.destroy()
            environment_SM.redraw(0)
        environment_sprites = []

        for item in environment_items:
            if item not in environment_items_deleted:
                idle_image = Image("environment Items/{}-idle.png".format(item))
                hover_image = Image("environment Items/{}-hover.png".format(item))
                t = Transform(child = idle_image, zoom = 1)
                environment_sprites.append(environment_SM.create(t))
                environment_sprites[-1].type = item
                environment_sprites[-1].idle_image = idle_image
                environment_sprites[-1].hover_image = hover_image

                #LA PAPELERA IMPORTANTEEEEEEEEEEEEEEEE
                if item == "papelera":
                    environment_sprites[-1].width = 150
                    environment_sprites[-1].height = 182
                    environment_sprites[-1].x = 50
                    environment_sprites[-1].y = 630

                elif item == "hambre":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 7
                    environment_sprites[-1].y = 1

                elif item == "sed":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 94
                    environment_sprites[-1].y = 1

                elif item == "aire":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 181
                    environment_sprites[-1].y = 1

                elif item == "dolor":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 268
                    environment_sprites[-1].y = 1

        i_overlap = False
        ie_overlap = False

        #for un_item in environment_sprites:
            #if un_item.type == "papelera":
                #startDrag(un_item)
                #break

    scene scene-0-bg
    call screen scene0


#Setup de la escena 1, la mesa.
label setupScene1:
    #Los nombres de los objetos del escenario.
    $environment_items = ["linterna", "brujula", "mechero", "cinta", "barajapoker", "papelera", "hambre", "sed", "aire", "dolor"]

    python:
        for item in environment_sprites:
            item.destroy()
            environment_SM.redraw(0)
        environment_sprites = []

        i_overlap = False
        ie_overlap = False

    python:
        #Esto no se que hace.
        for item in environment_items:
            if item not in environment_items_deleted:
                idle_image = Image("environment Items/{}-idle.png".format(item))
                hover_image = Image("environment Items/{}-hover.png".format(item))
                t = Transform(child = idle_image, zoom = 1)
                environment_sprites.append(environment_SM.create(t))
                environment_sprites[-1].type = item
                environment_sprites[-1].idle_image = idle_image
                environment_sprites[-1].hover_image = hover_image

                #Lo mismo para la linterna.
                if item == "linterna":
                    environment_sprites[-1].width = 170
                    environment_sprites[-1].height = 170
                    environment_sprites[-1].x = 1340
                    environment_sprites[-1].y = 490

                #Lo mismo para la brujula.
                elif item == "brujula":
                    environment_sprites[-1].width = 157
                    environment_sprites[-1].height = 133
                    environment_sprites[-1].x = 470
                    environment_sprites[-1].y = 590

                elif item == "mechero":
                    environment_sprites[-1].width = 160
                    environment_sprites[-1].height = 160
                    environment_sprites[-1].x = 500
                    environment_sprites[-1].y = 70

                elif item == "cinta":
                    environment_sprites[-1].width = 160
                    environment_sprites[-1].height = 110
                    environment_sprites[-1].x = 920
                    environment_sprites[-1].y = 430

                elif item == "barajapoker":
                    environment_sprites[-1].width = 159
                    environment_sprites[-1].height = 160
                    environment_sprites[-1].x = 1300
                    environment_sprites[-1].y = 170

                #LA PAPELERA IMPORTANTEEEEEEEEEEEEEEEE
                elif item == "papelera":
                    environment_sprites[-1].width = 150
                    environment_sprites[-1].height = 182
                    environment_sprites[-1].x = 50
                    environment_sprites[-1].y = 630

                elif item == "hambre":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 7
                    environment_sprites[-1].y = 1

                elif item == "sed":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 94
                    environment_sprites[-1].y = 1

                elif item == "aire":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 181
                    environment_sprites[-1].y = 1

                elif item == "dolor":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 268
                    environment_sprites[-1].y = 1

    scene scene-1-bg
    call screen scene1

#Setup de la escena 2, la estanteria.
label setupScene2:
    #Los nombres de los objetos del escenario.
    $environment_items = ["comida", "aguapocha", "oxigeno", "llave", "papelera", "hambre", "sed", "aire", "dolor"]

    python:
        for item in environment_sprites:
            item.destroy()
            environment_SM.redraw(0)
        environment_sprites = []

        i_overlap = False
        ie_overlap = False

    python:
        #Esto no se que hace.
        for item in environment_items:
            if item not in environment_items_deleted:
                idle_image = Image("environment Items/{}-idle.png".format(item))
                hover_image = Image("environment Items/{}-hover.png".format(item))
                t = Transform(child = idle_image, zoom = 1)
                environment_sprites.append(environment_SM.create(t))
                environment_sprites[-1].type = item
                environment_sprites[-1].idle_image = idle_image
                environment_sprites[-1].hover_image = hover_image

                #De la comida.
                if item == "comida":
                    environment_sprites[-1].width = 285
                    environment_sprites[-1].height = 213
                    environment_sprites[-1].x = 340
                    environment_sprites[-1].y = 300

                #Lo mismo para el agua pocha.
                elif item == "aguapocha":
                    environment_sprites[-1].width = 100
                    environment_sprites[-1].height = 240
                    environment_sprites[-1].x = 655
                    environment_sprites[-1].y = 635

                #Lo mismo para el oxigeno.
                elif item == "oxigeno":
                    environment_sprites[-1].width = 194
                    environment_sprites[-1].height = 420
                    environment_sprites[-1].x = 1150
                    environment_sprites[-1].y = 610

                elif item == "llave":
                    environment_sprites[-1].width = 70
                    environment_sprites[-1].height = 63
                    environment_sprites[-1].x = 310
                    environment_sprites[-1].y = 110

                #LA PAPELERA IMPORTANTEEEEEEEEEEEEEEEE
                elif item == "papelera":
                    environment_sprites[-1].width = 150
                    environment_sprites[-1].height = 182
                    environment_sprites[-1].x = 50
                    environment_sprites[-1].y = 630

                elif item == "hambre":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 7
                    environment_sprites[-1].y = 1

                elif item == "sed":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 94
                    environment_sprites[-1].y = 1

                elif item == "aire":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 181
                    environment_sprites[-1].y = 1

                elif item == "dolor":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 268
                    environment_sprites[-1].y = 1

    scene scene-2-bg
    call screen scene2

#Setup de la escena 3, el pasillo.
label setupScene3:
    stop sound
    hide screen inventory

    #Los nombres de los objetos del escenario.
    $environment_items = ["papelera", "caja", "botiquin", "gas", "hambre", "sed", "aire", "dolor"] #Hay que poner el gas lo ultimo.

    python:
        for item in environment_sprites:
            item.destroy()
            environment_SM.redraw(0)
        environment_sprites = []

        i_overlap = False
        ie_overlap = False

    python:
        #Esto no se que hace.
        for item in environment_items:
            if item not in environment_items_deleted:
                idle_image = Image("environment Items/{}-idle.png".format(item))
                hover_image = Image("environment Items/{}-hover.png".format(item))
                t = Transform(child = idle_image, zoom = 1)
                environment_sprites.append(environment_SM.create(t))
                environment_sprites[-1].type = item
                environment_sprites[-1].idle_image = idle_image
                environment_sprites[-1].hover_image = hover_image

                #LA PAPELERA IMPORTANTEEEEEEEEEEEEEEEE.
                if item == "papelera":
                    environment_sprites[-1].width = 150
                    environment_sprites[-1].height = 182
                    environment_sprites[-1].x = 50
                    environment_sprites[-1].y = 630

                #De la caja.
                elif item == "caja":
                    #Estos dos para el tamanyo.
                    environment_sprites[-1].width = 185
                    environment_sprites[-1].height = 173
                    #Y estos dos para la posicion.
                    environment_sprites[-1].x = 570
                    environment_sprites[-1].y = 610

                #Del botiquin.
                elif item == "botiquin":
                    #Estos dos para el tamanyo.
                    environment_sprites[-1].width = 185
                    environment_sprites[-1].height = 171
                    #Y estos dos para la posicion.
                    environment_sprites[-1].x = 1150
                    environment_sprites[-1].y = 620

                #La tuberia del gas.
                elif item == "gas":
                    environment_sprites[-1].width = 1300
                    environment_sprites[-1].height = 795
                    environment_sprites[-1].x = 0
                    environment_sprites[-1].y = 0

                elif item == "hambre":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 7
                    environment_sprites[-1].y = 1

                elif item == "sed":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 94
                    environment_sprites[-1].y = 1

                elif item == "aire":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 181
                    environment_sprites[-1].y = 1

                elif item == "dolor":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 268
                    environment_sprites[-1].y = 1

    if gaseado == True:
        play sound "audio/sonido_gas.ogg" loop

    hide screen ES
    show screen ES

    scene scene-3-bg
    call screen scene3

#Setup de la escena de la explosion.
label explosion:
    stop sound

    #image explosion = Movie(play = "explosion.webm")
    #show explosion

    hide screen inventory
    hide screen UI
    hide screen ES

    python:
        for item in environment_sprites:
            item.destroy()
            environment_SM.redraw(0)
        environment_sprites = []

        i_overlap = False
        ie_overlap = False

    #hide explosion
    "Yennefer" "PERO TÚ ERES GILIPOLLAAAAAAAAAAAAAS..."
    $ renpy.movie_cutscene("explosion.webm", delay = 7)
    #scene scene-explosion-bg
    #play sound "pitido.ogg"
    return

#Setup de la escena de la cueva.
label setupScenecueva:
    show screen UI
    show screen ES

    #Los nombres de los objetos del escenario.
    $environment_items = ["papelera", "calavera", "traductor", "accesorocoso", "rocas", "inscripcioninicio", "hambre", "sed", "aire", "dolor", "alertahambre", "alertased", "alertaaire", "alertadolor"]

    python:
        global contador_salud

        for item in environment_sprites:
            item.destroy()
            environment_SM.redraw(0)
        environment_sprites = []

        i_overlap = False
        ie_overlap = False



        #Las alertas.
        if "hambre" not in environment_items_deleted and "alertahambre" in environment_items_deleted:
            environment_items_deleted.pop(environment_items_deleted.index("alertahambre"))
        if "sed" not in environment_items_deleted and "alertased" in environment_items_deleted:
            environment_items_deleted.pop(environment_items_deleted.index("alertased"))
        if "aire" not in environment_items_deleted and "alertaaire" in environment_items_deleted:
            environment_items_deleted.pop(environment_items_deleted.index("alertaaire"))
        if "dolor" not in environment_items_deleted and "alertadolor" in environment_items_deleted:
            environment_items_deleted.pop(environment_items_deleted.index("alertadolor"))

        #Al entrar a esta escena se le anade hambre, aire y dolor.
        if "hambre" in environment_items_deleted:
            environment_items_deleted.pop(environment_items_deleted.index("hambre"))
            contador_salud += 1
        if "aire" in environment_items_deleted:
            environment_items_deleted.pop(environment_items_deleted.index("aire"))
            contador_salud += 1
        if "dolor" in environment_items_deleted:
            environment_items_deleted.pop(environment_items_deleted.index("dolor"))
            contador_salud += 1

    python:
        #Esto no se que hace.
        for item in environment_items:
            if item not in environment_items_deleted:
                idle_image = Image("environment Items/{}-idle.png".format(item))
                hover_image = Image("environment Items/{}-hover.png".format(item))
                t = Transform(child = idle_image, zoom = 1)
                environment_sprites.append(environment_SM.create(t))
                environment_sprites[-1].type = item
                environment_sprites[-1].idle_image = idle_image
                environment_sprites[-1].hover_image = hover_image

                #LA PAPELERA IMPORTANTEEEEEEEEEEEEEEEE.
                if item == "papelera":
                    environment_sprites[-1].width = 150
                    environment_sprites[-1].height = 182
                    environment_sprites[-1].x = 50
                    environment_sprites[-1].y = 630

                #La calavera.
                if item == "calavera":
                    environment_sprites[-1].width = 188
                    environment_sprites[-1].height = 173
                    environment_sprites[-1].x = 1437
                    environment_sprites[-1].y = 892

                #El acceso rocoso.
                elif item == "accesorocoso":
                    environment_sprites[-1].width = 980
                    environment_sprites[-1].height = 838
                    environment_sprites[-1].x = 460
                    environment_sprites[-1].y = 160

                #Las rocas.
                elif item == "rocas":
                    environment_sprites[-1].width = 980
                    environment_sprites[-1].height = 838
                    environment_sprites[-1].x = 460
                    environment_sprites[-1].y = 160

                #El traductor.
                elif item == "traductor":
                    environment_sprites[-1].width = 186
                    environment_sprites[-1].height = 240
                    environment_sprites[-1].x = 795
                    environment_sprites[-1].y = 400

                #La primera inscripcion.
                elif item == "inscripcioninicio":
                    environment_sprites[-1].width = 200
                    environment_sprites[-1].height = 635
                    environment_sprites[-1].x = 200
                    environment_sprites[-1].y = 220

                elif item == "hambre":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 7
                    environment_sprites[-1].y = 1

                elif item == "sed":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 94
                    environment_sprites[-1].y = 1

                elif item == "aire":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 181
                    environment_sprites[-1].y = 1

                elif item == "dolor":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 268
                    environment_sprites[-1].y = 1

                elif item == "alertahambre":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 60
                    environment_sprites[-1].y = 1

                elif item == "alertased":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 147
                    environment_sprites[-1].y = 1

                elif item == "alertaaire":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 234
                    environment_sprites[-1].y = 1

                elif item == "alertadolor":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 321
                    environment_sprites[-1].y = 1

    scene scene-cueva-bg
    call screen scenecueva

#Setup de la escena del coche.
label setupScenecoche:
    show screen UI
    show screen ES

    $contador_scenecoche += 1

    #Los nombres de los objetos del escenario.
    $environment_items = ["papelera", "llave2", "comida2", "caja2", "caja3", "maleterodark", "mazo", "hambre", "sed", "aire", "dolor", "alertahambre", "alertased", "alertaaire", "alertadolor"]

    python:
        global contador_salud

        for item in environment_sprites:
            item.destroy()
            environment_SM.redraw(0)
        environment_sprites = []

        i_overlap = False
        ie_overlap = False

        #Para agravar el dolor si te tomas el agua contaminada.
        if agravar == True and "dolor" not in environment_items_deleted and "alertadolor" in environment_items_deleted:
            environment_items_deleted.pop(environment_items_deleted.index("alertadolor"))

        if contador_scenecoche < 2:
            #Las alertas.
            if "hambre" not in environment_items_deleted and "alertahambre" in environment_items_deleted:
                environment_items_deleted.pop(environment_items_deleted.index("alertahambre"))
            if "sed" not in environment_items_deleted and "alertased" in environment_items_deleted:
                environment_items_deleted.pop(environment_items_deleted.index("alertased"))
            if "aire" not in environment_items_deleted and "alertaaire" in environment_items_deleted:
                environment_items_deleted.pop(environment_items_deleted.index("alertaaire"))
            if "dolor" not in environment_items_deleted and "alertadolor" in environment_items_deleted:
                environment_items_deleted.pop(environment_items_deleted.index("alertadolor"))

            #Al entrar a esta escena se le anade sed y dolor.
            if "sed" in environment_items_deleted:
                environment_items_deleted.pop(environment_items_deleted.index("sed"))
                contador_salud += 1
            if "dolor" in environment_items_deleted:
                environment_items_deleted.pop(environment_items_deleted.index("dolor"))
                contador_salud += 1

    python:
        #Esto no se que hace.
        for item in environment_items:
            if item not in environment_items_deleted:
                idle_image = Image("environment Items/{}-idle.png".format(item))
                hover_image = Image("environment Items/{}-hover.png".format(item))
                t = Transform(child = idle_image, zoom = 1)
                environment_sprites.append(environment_SM.create(t))
                environment_sprites[-1].type = item
                environment_sprites[-1].idle_image = idle_image
                environment_sprites[-1].hover_image = hover_image

                #LA PAPELERA IMPORTANTEEEEEEEEEEEEEEEE.
                if item == "papelera":
                    environment_sprites[-1].width = 150
                    environment_sprites[-1].height = 182
                    environment_sprites[-1].x = 50
                    environment_sprites[-1].y = 630

                #La oscuridad del maletero.
                elif item == "maleterodark":
                    environment_sprites[-1].width = 324
                    environment_sprites[-1].height = 236
                    environment_sprites[-1].x = 1215
                    environment_sprites[-1].y = 347

                #La comida 2.
                elif item == "comida2":
                    environment_sprites[-1].width = 250
                    environment_sprites[-1].height = 212
                    environment_sprites[-1].x = 1235
                    environment_sprites[-1].y = 390

                #La llave 2.
                elif item == "llave2":
                    environment_sprites[-1].width = 72
                    environment_sprites[-1].height = 63
                    environment_sprites[-1].x = 1415
                    environment_sprites[-1].y = 505

                #El mazo.
                elif item == "mazo":
                    environment_sprites[-1].width = 221
                    environment_sprites[-1].height = 240
                    environment_sprites[-1].x = 1680
                    environment_sprites[-1].y = 800

                #La caja 2.
                elif item == "caja2":
                    environment_sprites[-1].width = 185
                    environment_sprites[-1].height = 185
                    environment_sprites[-1].x = 1600
                    environment_sprites[-1].y = 570

                #La caja 3.
                elif item == "caja3":
                    environment_sprites[-1].width = 185
                    environment_sprites[-1].height = 185
                    environment_sprites[-1].x = 300
                    environment_sprites[-1].y = 570

                elif item == "hambre":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 7
                    environment_sprites[-1].y = 1

                elif item == "sed":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 94
                    environment_sprites[-1].y = 1

                elif item == "aire":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 181
                    environment_sprites[-1].y = 1

                elif item == "dolor":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 268
                    environment_sprites[-1].y = 1

                elif item == "alertahambre":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 60
                    environment_sprites[-1].y = 1

                elif item == "alertased":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 147
                    environment_sprites[-1].y = 1

                elif item == "alertaaire":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 234
                    environment_sprites[-1].y = 1

                elif item == "alertadolor":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 321
                    environment_sprites[-1].y = 1

        agravar = False

    scene scene-coche-bg
    call screen scenecoche

#Setup de la escena de la entrada al Nexo.
label setupSceneentrada:
    show screen UI
    show screen ES

    #Los nombres de los objetos del escenario.
    $environment_items = ["papelera", "botiquinleon", "oxigenoleon", "inscripcionentrada", "hambre", "sed", "aire", "dolor", "alertahambre", "alertased", "alertaaire", "alertadolor"]

    python:
        global contador_salud
        global caja_derecha

        for item in environment_sprites:
            item.destroy()
            environment_SM.redraw(0)
        environment_sprites = []

        i_overlap = False
        ie_overlap = False

        #Las alertas.
        if "hambre" not in environment_items_deleted and "alertahambre" in environment_items_deleted:
            environment_items_deleted.pop(environment_items_deleted.index("alertahambre"))
        if "sed" not in environment_items_deleted and "alertased" in environment_items_deleted:
            environment_items_deleted.pop(environment_items_deleted.index("alertased"))
        if "aire" not in environment_items_deleted and "alertaaire" in environment_items_deleted:
            environment_items_deleted.pop(environment_items_deleted.index("alertaaire"))
        if caja_derecha and "alertadolor" in environment_items_deleted:
            environment_items_deleted.pop(environment_items_deleted.index("alertadolor"))

        #Al entrar a esta escena se le anade oxigeno, sed, hambre y dolor.
        if "sed" in environment_items_deleted:
            environment_items_deleted.pop(environment_items_deleted.index("sed"))
        if "aire" in environment_items_deleted:
            environment_items_deleted.pop(environment_items_deleted.index("aire"))
        if "hambre" in environment_items_deleted:
            environment_items_deleted.pop(environment_items_deleted.index("hambre"))
        if "dolor" in environment_items_deleted:
            environment_items_deleted.pop(environment_items_deleted.index("dolor"))

        contador_salud = 4

    python:
        #Esto no se que hace.
        for item in environment_items:
            if item not in environment_items_deleted:
                idle_image = Image("environment Items/{}-idle.png".format(item))
                hover_image = Image("environment Items/{}-hover.png".format(item))
                t = Transform(child = idle_image, zoom = 1)
                environment_sprites.append(environment_SM.create(t))
                environment_sprites[-1].type = item
                environment_sprites[-1].idle_image = idle_image
                environment_sprites[-1].hover_image = hover_image

                #LA PAPELERA IMPORTANTEEEEEEEEEEEEEEEE.
                if item == "papelera":
                    environment_sprites[-1].width = 150
                    environment_sprites[-1].height = 182
                    environment_sprites[-1].x = 50
                    environment_sprites[-1].y = 630

                elif item == "botiquinleon":
                    environment_sprites[-1].width = 279
                    environment_sprites[-1].height = 227
                    environment_sprites[-1].x = 291
                    environment_sprites[-1].y = 552

                elif item == "oxigenoleon":
                    environment_sprites[-1].width = 352
                    environment_sprites[-1].height = 133
                    environment_sprites[-1].x = 1273
                    environment_sprites[-1].y = 574

                elif item == "inscripcionentrada":
                    environment_sprites[-1].width = 114
                    environment_sprites[-1].height = 373
                    environment_sprites[-1].x = 1485
                    environment_sprites[-1].y = 0

                elif item == "hambre":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 7
                    environment_sprites[-1].y = 1

                elif item == "sed":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 94
                    environment_sprites[-1].y = 1

                elif item == "aire":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 181
                    environment_sprites[-1].y = 1

                elif item == "dolor":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 268
                    environment_sprites[-1].y = 1

                elif item == "alertahambre":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 60
                    environment_sprites[-1].y = 1

                elif item == "alertased":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 147
                    environment_sprites[-1].y = 1

                elif item == "alertaaire":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 234
                    environment_sprites[-1].y = 1

                elif item == "alertadolor":
                    environment_sprites[-1].width = 80
                    environment_sprites[-1].height = 82
                    environment_sprites[-1].x = 321
                    environment_sprites[-1].y = 1


    scene scene-entrada-bg
    call screen sceneentrada

#Setup de la escena de la sala central del Nexo.
label setupScenesalacentral:
    hide screen ES
    show screen UI
    #Los nombres de los objetos del escenario.
    $environment_items = ["papelera", "artefacto", "artefactovitrina", "inscripcioncircularizq", "inscripcioncircularder", "artefactoactivao"]

    python:
        global lo_tengo
        global colocado
        global contador_acciones
        if lo_tengo == False and colocado == False:
            contador_acciones += 1
            
        for item in environment_sprites:
            item.destroy()
            environment_SM.redraw(0)
        environment_sprites = []

        i_overlap = False
        ie_overlap = False
        if contador_acciones >= 12:
            renpy.jump("eres_tonto")
        
    python:
        global abierto

        if abierto == False and "artefacto" not in environment_items_deleted and "artefactoactivao" not in environment_items_deleted:
            environment_items_deleted.append("artefacto")
            environment_items_deleted.append("artefactoactivao")
        elif abierto == True and "artefactovitrina" not in environment_items_deleted and activado == False:
            environment_items_deleted.append("artefactovitrina")
            if "artefacto" in environment_items_deleted:
                environment_items_deleted.pop(environment_items_deleted.index("artefacto"))
        elif activado == True and "artefacto" not in environment_items_deleted:
            environment_items_deleted.append("artefacto")
            if "artefactoactivao" in environment_items_deleted:
                environment_items_deleted.pop(environment_items_deleted.index("artefactoactivao"))

        #Esto no se que hace.
        for item in environment_items:
            if item not in environment_items_deleted:
                idle_image = Image("environment Items/{}-idle.png".format(item))
                hover_image = Image("environment Items/{}-hover.png".format(item))
                t = Transform(child = idle_image, zoom = 1)
                environment_sprites.append(environment_SM.create(t))
                environment_sprites[-1].type = item
                environment_sprites[-1].idle_image = idle_image
                environment_sprites[-1].hover_image = hover_image

                #LA PAPELERA IMPORTANTEEEEEEEEEEEEEEEE.
                if item == "papelera":
                    environment_sprites[-1].width = 150
                    environment_sprites[-1].height = 182
                    environment_sprites[-1].x = 50
                    environment_sprites[-1].y = 630

                elif item == "artefacto":
                    environment_sprites[-1].width = 410
                    environment_sprites[-1].height = 684
                    environment_sprites[-1].x = 769
                    environment_sprites[-1].y = 80

                elif item == "artefactovitrina":
                    environment_sprites[-1].width = 596
                    environment_sprites[-1].height = 754
                    environment_sprites[-1].x = 670
                    environment_sprites[-1].y = 45

                elif item == "artefactoactivao":
                    environment_sprites[-1].width = 500
                    environment_sprites[-1].height = 665
                    environment_sprites[-1].x = 651
                    environment_sprites[-1].y = 61

                elif item == "inscripcioncircularizq":
                    environment_sprites[-1].width = 361
                    environment_sprites[-1].height = 248
                    environment_sprites[-1].x = 324
                    environment_sprites[-1].y = 146

                elif item == "inscripcioncircularder":
                    environment_sprites[-1].width = 356
                    environment_sprites[-1].height = 224
                    environment_sprites[-1].x = 1250
                    environment_sprites[-1].y = 161

    scene scene-salacentral-bg
    call screen scenesalacentral

#Setup de la escena de la sala de la izquierda del nexo.
label setupScenesalaizquierda:
    show screen UI

    #Los nombres de los objetos del escenario.
    $environment_items = ["papelera", "zonaoscura", "cadaver"]

    python:
        global lo_tengo
        global colocado
        global contador_acciones
        if lo_tengo == False and colocado == False:
            contador_acciones += 1

        for item in environment_sprites:
            item.destroy()
            environment_SM.redraw(0)
        environment_sprites = []

        i_overlap = False
        ie_overlap = False

    python:
        #Esto no se que hace.
        for item in environment_items:
            if item not in environment_items_deleted:
                idle_image = Image("environment Items/{}-idle.png".format(item))
                hover_image = Image("environment Items/{}-hover.png".format(item))
                t = Transform(child = idle_image, zoom = 1)
                environment_sprites.append(environment_SM.create(t))
                environment_sprites[-1].type = item
                environment_sprites[-1].idle_image = idle_image
                environment_sprites[-1].hover_image = hover_image

                #LA PAPELERA IMPORTANTEEEEEEEEEEEEEEEE.
                if item == "papelera":
                    environment_sprites[-1].width = 150
                    environment_sprites[-1].height = 182
                    environment_sprites[-1].x = 50
                    environment_sprites[-1].y = 630

                elif item == "zonaoscura":
                    environment_sprites[-1].width = 471
                    environment_sprites[-1].height = 395
                    environment_sprites[-1].x = 726
                    environment_sprites[-1].y = 157

                elif item == "cadaver":
                    environment_sprites[-1].width = 410
                    environment_sprites[-1].height = 300
                    environment_sprites[-1].x = 700
                    environment_sprites[-1].y = 540

    scene scene-salaizquierda-bg
    call screen scenesalaizquierda

#Setup de la escena de la oscuridad con dibujos.
label setupSceneoscuridad:
    hide screen ES
    hide screen inventario
    hide screen UI

    #Los nombres de los objetos del escenario.
    $environment_items = ["luz"]

    python:
        global lo_tengo
        global colocado
        global contador_acciones
        if lo_tengo == False and colocado == False:
            contador_acciones += 1

        for item in environment_sprites:
            item.destroy()
            environment_SM.redraw(0)
        environment_sprites = []

        i_overlap = False
        ie_overlap = False

    python:
        #Esto no se que hace.
        for item in environment_items:
            if item not in environment_items_deleted:
                idle_image = Image("environment Items/{}-idle.png".format(item))
                hover_image = Image("environment Items/{}-hover.png".format(item))
                t = Transform(child = idle_image, zoom = 1)
                environment_sprites.append(environment_SM.create(t))
                environment_sprites[-1].type = item
                environment_sprites[-1].idle_image = idle_image
                environment_sprites[-1].hover_image = hover_image

                if item == "luz":
                    environment_sprites[-1].width = 3840
                    environment_sprites[-1].height = 2160
                    environment_sprites[-1].x = 772
                    environment_sprites[-1].y = 80

        for un_item in environment_sprites:
            if un_item.type == "luz":
                startDrag(un_item)
                break

    scene scene-oscuridad-bg
    call screen sceneoscuridad

#Setup de la escena de la sala de la derecha del nexo.
label setupScenesaladerecha:
    show screen UI

    #Los nombres de los objetos del escenario.
    $environment_items = ["papelera", "soporteencendido", "soporteapagado", "sangre"]

    python:
        global lo_tengo
        global colocado
        global contador_acciones
        if lo_tengo == False and colocado == False:
            contador_acciones += 1

        for item in environment_sprites:
            item.destroy()
            environment_SM.redraw(0)
        environment_sprites = []

        i_overlap = False
        ie_overlap = False
        
        if intentos <= 0:
            renpy.jump("eres_tonto")

    python:
        #Esto no se que hace.
        for item in environment_items:
            if item not in environment_items_deleted:
                idle_image = Image("environment Items/{}-idle.png".format(item))
                hover_image = Image("environment Items/{}-hover.png".format(item))
                t = Transform(child = idle_image, zoom = 1)
                environment_sprites.append(environment_SM.create(t))
                environment_sprites[-1].type = item
                environment_sprites[-1].idle_image = idle_image
                environment_sprites[-1].hover_image = hover_image

                #LA PAPELERA IMPORTANTEEEEEEEEEEEEEEEE.
                if item == "papelera":
                    environment_sprites[-1].width = 150
                    environment_sprites[-1].height = 182
                    environment_sprites[-1].x = 50
                    environment_sprites[-1].y = 630

                #El soporte encendido.
                if item == "soporteencendido":
                    environment_sprites[-1].width = 516
                    environment_sprites[-1].height = 289
                    environment_sprites[-1].x = 735
                    environment_sprites[-1].y = 535

                #El soporte apagado.
                if item == "soporteapagado":
                    environment_sprites[-1].width = 516
                    environment_sprites[-1].height = 289
                    environment_sprites[-1].x = 735
                    environment_sprites[-1].y = 535

                #La sangre de uno de los del otro lado.
                if item == "sangre":
                    environment_sprites[-1].width = 270
                    environment_sprites[-1].height = 198
                    environment_sprites[-1].x = 1592
                    environment_sprites[-1].y = 595

    scene scene-saladerecha-bg
    call screen scenesaladerecha

#Setup de la escena de la pantalla del traductor.
label setupScenepantalla:
    hide screen inventory
    hide screen UI

    #Los nombres de los objetos del escenario.
    $environment_items = ["iconohumano", "iconoojo", "iconotarro", "iconoportal", "iconoartefacto"]

    python:
        for item in environment_sprites:
            item.destroy()
            environment_SM.redraw(0)
        environment_sprites = []

        i_overlap = False
        ie_overlap = False

    python:
        global abierto
        global cont_aciertos
        global cont_pulsados
        global intentos

        #Esto no se que hace.
        for item in environment_items:
            if item not in environment_items_deleted:
                idle_image = Image("environment Items/{}-idle.png".format(item))
                hover_image = Image("environment Items/{}-hover.png".format(item))
                t = Transform(child = idle_image, zoom = 1)
                environment_sprites.append(environment_SM.create(t))
                environment_sprites[-1].type = item
                environment_sprites[-1].idle_image = idle_image
                environment_sprites[-1].hover_image = hover_image

                if item == "iconohumano":
                    environment_sprites[-1].width = 216
                    environment_sprites[-1].height = 437
                    environment_sprites[-1].x = 95
                    environment_sprites[-1].y = 342

                elif item == "iconoojo":
                    environment_sprites[-1].width = 373
                    environment_sprites[-1].height = 216
                    environment_sprites[-1].x = 402
                    environment_sprites[-1].y = 431

                elif item == "iconotarro":
                    environment_sprites[-1].width = 189
                    environment_sprites[-1].height = 275
                    environment_sprites[-1].x = 886
                    environment_sprites[-1].y = 392

                elif item == "iconoportal":
                    environment_sprites[-1].width = 284
                    environment_sprites[-1].height = 339
                    environment_sprites[-1].x = 1202
                    environment_sprites[-1].y = 370

                elif item == "iconoartefacto":
                    environment_sprites[-1].width = 290
                    environment_sprites[-1].height = 489
                    environment_sprites[-1].x = 1572
                    environment_sprites[-1].y = 294

        if cont_aciertos >= 5:
            abierto = True
            characterSay(who = "Traductor", what = ["Has introducido la secuencia correcta."])
            renpy.play("acierto.mp3")
            renpy.play("vitrina.ogg")
            renpy.jump("setupScenesaladerecha")
        elif cont_aciertos != cont_pulsados and cont_pulsados >= 5:
            cont_pulsados = 0
            cont_aciertos = 0
            characterSay(who = "Traductor", what = ["Error de autenticación."])
            for item in environment_items:
                if (item == "iconoartefacto" or item == "iconohumano" or item == "iconoojo" or item == "iconoportal" or item == "iconotarro") and item in environment_items_deleted:
                    environment_items_deleted.pop(environment_items_deleted.index(item))
            renpy.play("error.mp3")
            intentos -= 1
            renpy.jump("setupScenesaladerecha")

    scene scene-pantalla-bg
    call screen scenepantalla

#Escena cuando se te acumulan muchos sintomas.
label setupScenemuertemuchos:
    hide screen inventory
    hide screen UI
    hide screen ES

    python:
        for item in environment_sprites:
            item.destroy()
            environment_SM.redraw(0)
        environment_sprites = []

        i_overlap = False
        ie_overlap = False

    "" "Tu cuerpo no ha aguantado más."
    "Pista:" "No dejes que se acumulen tres o más síntomas antes de continuar el trayecto."
    return

#Escena cuando no tratas el hambre a tiempo.
label setupScenemuertehambre:
    hide screen inventory
    hide screen UI
    hide screen ES

    python:
        for item in environment_sprites:
            item.destroy()
            environment_SM.redraw(0)
        environment_sprites = []

        i_overlap = False
        ie_overlap = False

    "" "Has muerto de hambre."
    "Pista:" "No ignores un síntoma durante demasiado tiempo."
    "Pista:" "El indicador rojo te dirá qué síntomas debes tratar sí o sí antes de continuar el trayecto."
    return

#Escena cuando no tratas la sed a tiempo.
label setupScenemuertesed:
    hide screen inventory
    hide screen UI
    hide screen ES

    python:
        for item in environment_sprites:
            item.destroy()
            environment_SM.redraw(0)
        environment_sprites = []

        i_overlap = False
        ie_overlap = False

    "" "Has muerto de sed."
    "Pista:" "No ignores un síntoma durante demasiado tiempo."
    "Pista:" "El indicador rojo te dirá qué síntomas debes tratar sí o sí antes de continuar el trayecto."
    return

#Escena cuando no tratas la falta de oxigeno a tiempo.
label setupScenemuerteaire:
    hide screen inventory
    hide screen UI
    hide screen ES

    python:
        for item in environment_sprites:
            item.destroy()
            environment_SM.redraw(0)
        environment_sprites = []

        i_overlap = False
        ie_overlap = False

    "" "Has muerto por falta de oxígeno."
    "Pista:" "No ignores un síntoma durante demasiado tiempo."
    "Pista:" "El indicador rojo te dirá qué síntomas debes tratar sí o sí antes de continuar el trayecto."
    return

#Escena cuando no tratas el dolor a tiempo.
label setupScenemuertedolor:
    hide screen inventory
    hide screen UI
    hide screen ES

    python:
        for item in environment_sprites:
            item.destroy()
            environment_SM.redraw(0)
        environment_sprites = []

        i_overlap = False
        ie_overlap = False

    "" "Tu cuerpo no ha aguantado el malestar físico."
    "Pista:" "No ignores un síntoma durante demasiado tiempo."
    "Pista:" "El indicador rojo te dirá qué síntomas debes tratar sí o sí antes de continuar el trayecto."
    return

transform half_size:
    zoom 1










#########################################
#FUNCTION
#########################################
'''
"Function"/pseudo-function
calls the qte screen
parameters are:
    - amount of time given
    - total amount of time (is usually the same as above)
    - timer decreasing interval
    - the key/keyboard input to hit in the quick time event
    - the x alignment of the bar/box
    - the y alignment of the bar/box
'''
#Por si no entiendes lo de arriba, esto es para los Quick Time Events.
label qte_setup(time_start, time_max, interval, trigger_key, x_align, y_align):

    $ time_start = time_start
    $ time_max = time_max
    $ interval = interval
    $ trigger_key = trigger_key
    $ x_align = x_align
    $ y_align = y_align

    call screen qte_simple
    # can change to call screen qte_button to switch to button mode

    $ pulsado = _return

    if pulsado == 1:
        $ cont = cont + 1
    else:
        $ cont = -1
    # 1 if key was hit in time, 0 if key not

    return

############################################
#SCREEN
############################################
screen qte_simple:
    #key input qte

    timer interval repeat True action If(time_start > 0.0, true=SetVariable('time_start', time_start - interval), false=[Return(0), Hide('qte_simple')])
    # timer, using variables from label qte_setup
    # false is the condition if the timer runs out - and this will be reached if the user doesn't get hit the key on time

    key trigger_key action ( Return(1) )
    # the "key detector" (ends qte_event by returning 1)

    vbox:
        xalign x_align
        yalign y_align
        spacing 25
        # vbox arrangement

        text trigger_key:
            xalign 0.5
            color "#fff"
            size 36
            #outlines [ (2,"#000000",0,0) ]
            # text showing the key to press

        bar:
            value time_start
            range time_max
            xalign 0.5
            xmaximum 300
            if time_start < (time_max * 0.25):
                left_bar "#f00"
                # this is the part that changes the colour to red if the time reaches less than 25%

label setupQTEPrueba:
    scene scene-marte1-bg
    show militonto chico1
    "Mysco Jhones" "¡¡¡¡¡Te voy a matar hijo de puta!!!!!"
    "Yennefer" "Mierda, un caralpargata del gobierno, ¡esquívale usando el teclado!"

    $ cont = 0

    #call qte_setup(0.5, 0.5, 0.01, renpy.random.choice(arr_keys), renpy.random.randint(1, 9) * 0.1, renpy.random.randint(1, 9) * 0.1)
    # "Function Call" - see label qte_setup for detail on "function"
    # in the above, I randomly select a key from a previously defined set of keys (arr_keys), and randomise the location

    while cont < 6 and cont >= 0:
        call qte_setup(1.25, 1.25, 0.01, renpy.random.choice(arr_keys), renpy.random.randint(1, 9) * 0.1, renpy.random.randint(1, 9) * 0.1) from _call_qte_setup
        # to repeat the qte events until it is missed

    if cont >= 6:
        "Mysco Jhones" "¡¡¡¡Hostia, me ha esquivado todas!!!!"
        menu:
            "¿Qué le haces al Tusco Jones este?"
            "Le piso la cabeza":
                "Mysco Jhones" "¡¡¡CABROOOOOON...!!!"
                hide militonto chico1
                "(Mysco Jhones han perecido)."
            "Le doy un abrazo":
                "Mysco Jhones" "¿Pero qué eres, maricón?"
                jump setupQTEPrueba
    else:
        "{b}GAME OVER{/b}"
    return


















# Código del renpy de los huevos

# Declaración de los personajes de la historia

define c = Character("Cidolfus", color="#ffcccc")
define m = Character("Yennefer", color="#54BB9D")
define psj = Character("[name]", color="#830606")
define m1 = Character("Michael", color="#54BB9D")
define m2 = Character("Christopher", color="#54ADBB")
define yen2 = Character("¿Yennefer...?", color = "#54BB9D")

image tormenta = Movie(play="tormenta.webm", size = (1920,1080), loop=True)

# "Main" del juego. Aquí va todo el código. Diálogos, decisiones, inputs, interacciones, etc...


label start:
    $config.rollback_enabled = False
    $quick_menu = True
    $environment_SM = SpriteManager(update = environmentUpdate, event = environmentEvents)
    $inventory_SM = SpriteManager(update = inventoryUpdate, event = inventoryEvents)
    $environment_sprites = []
    $inventory_sprites = []
    $environment_items = []
    $inventory_items = []
    $environment_item_names = []
    $inventory_item_names = ["Llave", "Linterna", "Pilas", "Suero de Reactivación Temporal", "Brujula", "Mechero", "Cinta aislante", "Comida", "Agua Pocha", "Oxígeno", "Botiquín", "Baraja de cartas", "Calavera", "Traductor", "Mazo", "Pastillas potabilizadoras", "Agua", "Fluido desconocido"] #Nombre de los objetos del inventario.
    $environment_items_deleted = ["dolor", "alertahambre", "alertased", "alertaaire", "alertadolor"]
    $current_scene = "scene0"
    $inventory_rb_enabled = False
    $inventory_lb_enabled = False
    $environment_rb_enabled = False
    $environment_lb_enabled = False
    $inventory_slot_size = (215, 196)
    $inventory_slot_padding = 22
    $inventory_first_slot_x = 285 #La X de los items que van al inventario.
    $inventory_size = 0
    $dialogue = {}
    $inventory_drag = False
    $environment_drag = False
    $item_dragged = ""
    $mousepos = (0.0, 0.0)
    $i_overlap = False
    $ie_overlap = False
    $gaseado = True
    $sepultado = True
    $tapado = True
    $ocultado = True
    $contador_scenecoche = 0
    $agravar = False
    $caja_derecha = False
    $abierto = False
    $colocado = False
    $cont_aciertos = 0
    $cont_pulsados = 0
    $activado = False
    $despertado = False
    $contador_acciones = 0
    $lo_tengo = False
    $intentos = 5

    $estado_salud = ["hambre", "sed", "aire"]
    $estado_salud_icons = []
    $estado_salud_deleted = []
    $contador_salud = 3


    $cont = 0 #continue variable
    $arr_keys = ["a", "c", "e", "K_UP", "K_SPACE"] #list of keyboard inputs to be selected from. See https://www.pygame.org/docs/ref/key.html for more keys








    

    #Video de introducción antes del input para soliticar el nombre del usuario. Video, imágenes o cualquier mierda que haga de prólogo y no se sienta forzado

    $renpy.movie_cutscene("intro.webm")

    scene pantalla with dissolve 

    play sound "audio/sonidos/ordenador.mp3" loop

    python:
        name = renpy.input("Introduzca su nombre: ")        #poner sonidos que suenen a informática (ni puta idea)

        name = name.strip() or "Clive"
 

    menu:
        "Tu nombre es {i}[name]{/i}. ¿Es correcto?"

        "Sí, es correcto.":

            "Identificación completada."
            jump continuar_historia                                 # jump setupScene0

        "No, ese no es mi nombre.":
            jump bucle_nombre

    label bucle_nombre:

    python:
        name = renpy.input("En ese caso, introduzca su nombre correctamente: ")

    menu:
        "Tu nombre es {i}[name]{/i}. ¿Es correcto?"

        "Sí, es correcto.":

            "Identificación completada."
            call continuar_historia from _call_continuar_historia                             

        "No, ese no es mi nombre.":
            jump bucle_nombre


    label continuar_historia:

        stop sound fadeout 1

        image bg_narrador = "Scenes/bg_narrador.png"

        scene bg_narrador with dissolve

        "Tienes una última reunión antes de despegar."

        play sound "audio/sonidos/jadeo.mp3" loop

        "Te has despistado y has llegado 10 minutos tarde."

        "Hiperventilando, llegas preocupado al laboratorio."

        stop sound fadeout 2
    

    image bg_laboratorio = "Scenes/Laboratorio terrestre.png"    
    
    scene bg_laboratorio with Dissolve(4.0)

    image militar1 = "militares/militar.png"

    "Ves a dos militares a lo lejos."

    play sound "audio/sonidos/ruido.mp3" fadein 2 loop

    "Parece que esperaban tu llegada."

    show militar1 at right with dissolve

    m1 "Hablando del rey de Roma."

    m1 "En el registro pone que te llamas..."

    m1 "{i}[name]{/i}, ¿cierto?"

    m1 "Que sepas que has llegado tarde a tu primera expedición."

    m1 "Hay que intentar ser más puntuales, sobre todo si se trata de casos como estos."

    image militar2 = "militares/militar 2.png"

    show militar2 at left with dissolve

    m2 "¡Anda, pero si has llegado por fin!"

    m2 "Hay que ver... "

    m2 "No nos sobra tiempo como para darte sermones."

    m2 "Adelante, la científica Yennefer te está esperando."

    hide militar1 with Dissolve(0.2)
    hide militar2 with Dissolve(0.2)
    
    # play sound "audio/sonidos/pasos.mp3"
    "Avanzas a la sala de reunión." 
    # stop sound fadeout 1
    
    #cambio de background 

    image cientifica_normal = "cientifica/cientifica_normal.png"

    show cientifica_normal at right with Dissolve(2.0)

    m "¡A quién tenemos por aquí!"

    m "Ya me estaba mentalizando de que no ibas venir."

    m "Vamos a ver... Lo primero de todo."

    hide cientifica_normal

    image cientifica_enfadada = "cientifica/cientifica_enfadada.png"
    show cientifica_enfadada at right 

    menu:
        m "¡¿Se puede saber por qué has llegado tarde, {i}[name]{/i}?!"

        "Discúlpeme, señora Allison. Entre unas cosas y otras no he podido llegar al tiempo establecido.":

            call cortés_1 from _call_cortés_1

        "El comunicado me llegó hace apenas 2 horas, he intentado venir lo más rápido posible. No es culpa mía.":

            call cabronazo_1 from _call_cabronazo_1
    
    m "Ponte el traje. No tenemos tiempo que perder."

    stop sound fadeout 2

    #sonidos de ponerse traje

    scene bg_narrador with dissolve

    "Te diriges al cuarto del vestuario."

    play sound "audio/sonidos/traje.mp3"

    "Sin pensarlo mucho más, procedes a ponerte el traje espacial para el viaje."

    m "¿Estás listo, {i}[name]{/i}?"

    stop sound fadeout 1
    "Yennefer te está esperando." 
    
    "Te das prisa y vuelves."

    scene bg_laboratorio with Dissolve(2.0)
    image cientifica_vestida = "cientifica/cientifica_vestida.png"
    show cientifica_vestida at right with Dissolve(2.0)

    m "¿Estamos preparados?"

    m "Adelante, la nave nos está esperando para despegar."

    play sound "audio/sonidos/pasos.mp3"
    pause 3.0
    play sound "audio/sonidos/nave.mp3"


    scene bg_narrador with dissolve
    
    "Entras en la nave junto a la científica Yennefer."

    stop sound fadeout 1
    "No sabes el tipo de circunstancias a las que te vas a enfrentar."

    "Te encuentras nervioso, pero intentas disimularlo."

    "La nave ya ha despegado, no hay vuelta atrás."

    $renpy.movie_cutscene("viaje.webm")

    image laboratorio_terrestre = "Scenes/scene-0-bg.png"    
    
    scene laboratorio_terrestre with Dissolve(4.0)            

    play music "audio/musica mu/inventario.mp3" volume 0.1 fadein 2 loop

    image astronauta_hablando = "Astronauta/astronauta_hablando.png"
    show astronauta_hablando at right with Dissolve(1.0)

    show screen UI  
    show screen ES

    m "Hemos llegado, al fin. Estamos en la base que nos ha preparado el gobierno en Marte."

    m "Necesitaremos provisiones para el viaje. El Nexo se encuentra a 30 kilómetros de donde estamos."

    m "Elige bien lo que te vas a llevar. Considera llevarte únicamente {b}lo esencial{/b}."

    m "No sé hace cuánto que no te encomendaban una misión, pero..."

    m "Por si acaso, te recuerdo que el traje mide tus constantes vitales."

    m "No es necesario tratar todos los síntomas, pero {b}no podremos continuar si se muestran más de dos{/b}."

    m "Aún así, no puedes ignorar {b}los síntomas graves{/b}."

    m "Avísame cuando estés preparado."

    hide astronauta_hablando

    jump setupScene0

label camino_tormenta:

    python:
        #Si no tratas un sintoma a tiempo.
        if "alertahambre" not in environment_items_deleted:
            renpy.jump("setupScenemuertehambre")
        if "alertased" not in environment_items_deleted:
            renpy.jump("setupScenemuertesed")
        if "alertaaire" not in environment_items_deleted:
            renpy.jump("setupScenemuerteaire")
        if "alertadolor" not in environment_items_deleted:
            renpy.jump("setupScenemuertedolor")

    hide screen inventory
    hide screen UI
    hide screen ES

    stop music fadeout 2
    "Has terminado de prepararte."

    "Eres consciente de que la aventura comienza aquí."

    "Por alguna razón, cada vez estás menos nervioso y con más ganas."

    #escenario de marte mientras van hacia El Nexo. Sonido de puerta cerrándose y pasos alejándose dando a entender de que están partiendo
    #imagen de austronauta hablando

    image marte = "Scenes/llegada_marte.jpg"    
    image astronauta_hablando = "Astronauta/astronauta_hablando.png"
    image astronauta_normal = "Astronauta/astronauta_normal.png"
    image astronauta_saludando = "Astronauta/astronauta_saludando.png"
    
    m "¿Estás listo ya, no?"

    m "Vamos, he recibido señales del gobierno. Quieren que nos demos prisa."

    #imagen de austronauta parada

    scene bg_narrador with dissolve

    "Estás preparado para las adversidades que puedan acontecer."

    "Sales de la base y miras a lo lejos."
    
    scene marte with Dissolve(4.0) 
    play sound "audio/sonidos/pasos_marte.mp3" loop
    play music "audio/musica mu/brothers.mp3" fadein 3 loop
    "Yennefer y tú empezáis a partir hacia El Nexo."        
    

    show astronauta_normal at right with Dissolve(1.5)
    

    m "Bueeeno..."

    m "Cuéntame cómo vas."

    m "Avanzamos sin pausa pero con algo tendremos que entretenernos."

    menu:
        m "¿Ya estás menos nervioso?"

        "¡¿Cómo sabes que estaba nervioso?!":
            jump estar_nervioso
        
        "Sí, me empiezo a sentir mucho más seguro a tu lado.":
            jump pajero1

label estar_nervioso:

    "Escuchas a Yennefer reírse."
    
    m "Pero si se te veía en la cara."

    m "La tenías blanca en el viaje."

    m "No te preocupes."

    m "Te mentiría si te dijera que yo no lo estaba..."             #SUSCEPTIBLE A CAMBIOS

    m "Así que no sientas vergüenza."

    m "Ahora estás mucho más confiado. Eso también se nota."

    m "Y eso es lo importante."

    jump superar_tormenta

label pajero1:

    "Ves a Yennefer sorprenderse por tu respuesta."

    m "Vaya..."

    m "Eres bastante sincero."

    m "Normalmente, los compañeros que he tenido no son tan directos."      

    m "Tengo que decir que empiezas a caerme bien."

    m "Aunque hayas llegado 10 minutos tarde..."

    m "Es algo que no olvidaré."

    "Intentas evitarlo, pero te acaba haciendo gracia."

    "Yennefer se ríe contigo."

    jump superar_tormenta

label superar_tormenta:
    hide astronauta_hablando
    scene bg_narrador with Dissolve(1.0)

    stop music fadeout 2
    stop sound fadeout 1

    "Cuando todo iba bien, empiezas a notar el ambiente raro."
    play sound "audio/sonidos/tormenta.mp3" volume 0.7 fadein 7 loop
    
    "Mientras caminas, una tormenta inesperada se cierne sobre ti, desencadenando una furia de viento y polvo."

    m "¡No puede ser!"
    play music "audio/musica mu/tormenta.mp3" volume 0.6 fadein 2 loop
    m "¡¿Ves esa tormenta que se aproxima?! ¡Necesitamos apresurarnos y encontrar un refugio!"

    show tormenta with Dissolve(2.0)

    m "¡Ten cuidado, {i}[name]{/i}, cúbrete bien!  "

    "Sientes la intensidad de la tormenta mientras luchas por avanzar, cada paso se convierte en una batalla contra la fuerza implacable de la naturaleza."

    #Quick Time Event  

    $ cont = 0

    #call qte_setup(0.5, 0.5, 0.01, renpy.random.choice(arr_keys), renpy.random.randint(1, 9) * 0.1, renpy.random.randint(1, 9) * 0.1)
    # "Function Call" - see label qte_setup for detail on "function"
    # in the above, I randomly select a key from a previously defined set of keys (arr_keys), and randomise the location

    while cont < 16 and cont >= 0:
        call qte_setup(1.25, 1.25, 0.01, renpy.random.choice(arr_keys), renpy.random.randint(1, 9) * 0.1, renpy.random.randint(1, 9) * 0.1) from _call_qte_setup_1
        # to repeat the qte events until it is missed

    if cont >= 16:
        scene bg_narrador with Dissolve(1.0)
        stop sound fadeout 1
        pause 2.0
        play sound "audio/sonidos/jadeo.mp3" fadein 2 loop
        stop music fadeout 2

        "Ha sido duro, pero habéis podido sobrevivir a la tormenta."

        stop sound fadeout 1

        m "Dios mío."

        m "Pensaba que nuestro viaje terminaba aquí."

        "Luego de experimentar una horrible tormenta, vuelves a mirar al horizonte."

        "Una mirada llena de satisfacción."

        play music "audio/sonidos/silencioespacial.mp3" fadein 2 loop

        image marte2 = "Scenes/escenario_marte_2.png" 

        scene marte2 with Dissolve(2.0)

        show astronauta_saludando at right with Dissolve(2.0)

        m "¡¡¡Bien hecho!!!"

        m "No sé cómo, pero hemos sobrevivido a la tormenta."

        menu:
            m "¿Te encuentras bien, {i}[name]{/i}? Parecías sufrir bastante."
            "Estoy bien. Es que, como puedes imaginar, no estoy acostumbrado a este tipo de situaciones.":
                jump continuar_adelante

            "Fue complicado, pero hemos conseguido salir de esta. ¿Qué más nos esperará ahí fuera?":
                jump siguiente_paso
    else:
        "{b}GAME OVER{/b}"
        return

label continuar_adelante:

    #Astronauta riéndose y sonidos de risas mujer (opcional)
    "Ves que a Yennefer le ha hecho gracia tu respuesta."

    m "Me alegra que al menos te lo tomes con humor."

    m "No me gustan las personas amargadas incapaces de seguir adelante, ¿sabes?"

    m "Continuemos, aún nos queda más de la mitad del camino."
    # stop music fadeout 2

    jump encuentro_coche

label siguiente_paso:

    m "Prefiero no pensar en ello."

    m "No tenemos tiempo para quejas ni estar pensando en lo que ha pasado."

    m "Continuemos."

    # stop music fadeout 2
    jump encuentro_coche

label encuentro_coche:


    play sound "audio/sonidos/pasos_marte.mp3" fadein 2 loop

    scene bg_narrador with Dissolve(1.5)

    "Seguís vuestro camino hacia El Nexo."

    "Por alguna razón, cada vez estás más emocionado."

    "Llegas a la conclusión de que, a pesar de afrontar peligros, este viaje te hace sentir vivo."

    "Más vivo que nunca."

    "Mientras camináis, parecéis ver un vehículo a lo lejos."

    m "¿Eso es un coche?"

    m "Parece ser que lleva bastante tiempo aquí."

    m "¡El maletero está abierto!"

    play music "audio/musica mu/The Museum.mp3" volume 0.2

    # stop music fadeout 2
    stop sound fadeout 2
    jump setupScenecoche


label camino_cueva:
    python:
        #Si no tratas un sintoma a tiempo.
        if "alertahambre" not in environment_items_deleted:
            renpy.jump("setupScenemuertehambre")
        if "alertased" not in environment_items_deleted:
            renpy.jump("setupScenemuertesed")
        if "alertaaire" not in environment_items_deleted:
            renpy.jump("setupScenemuerteaire")
        if "alertadolor" not in environment_items_deleted:
            renpy.jump("setupScenemuertedolor")

    hide screen inventory
    hide screen UI
    hide screen ES

    image marte_crater = "Scenes/marte_crater.png"
    scene marte_crater with Dissolve(2.0)

    show astronauta_saludando at right with Dissolve(1.0)

    m "¡Qué suerte hemos tenido!"

    m "Este coche lleno de provisiones nos ha venido genial."
    

    m "Pero..."

    hide astronauta_saludando

    show astronauta_hablando at right 

    m "¿De dónde habrá salido?"

    m "¿Quién lo habrá utilizado?"

    m "Ya podrían habernos facilitado material así a nosotros."

    m "Ya hubiéramos llegado..."

    menu:
        m "La verdad es que se nota que no invierten mucho en nosotros..."
        "Alguna razón tendrán. Tampoco estamos tan lejos como para malgastar recursos en llevar un coche.":
            m "Quizás tengas razón."
            m "No he pensado en lo difícil que puede llegar a ser."
            m "Gracias por tu punto de vista."
            m "Me alegro de contar con alguien inteligente."
            hide astronauta_hablando with Dissolve(2.0)
        "Tienes toda la razón. Hoy en día hay materiales muy livianos que nos permitirían el uso de un vehículo aquí.":
            m "Gracias por tu comprensión."
            m "Está bien tener a alguien que te entienda."
            m "Sobre todo teniedo que pasar tanto tiempo lejos de casa."
            hide astronauta_hablando with Dissolve(2.0)

    "Tienes ganas de continuar."
    
    "Ves a Yennefer moviendo la cabeza intentado ver algo."

    m "Oye, ¿eso de ahí es una especie de cueva?"

    "Fuerzas la vista y lo confirmas."

    m "¿Crees que pueda haber algo interesante?"

    menu:
        m "¿Deberíamos entrar a inspeccionarla?"
        "Sí, creo puede haber algo importante.":
            stop music fadeout 2
            play music "audio/musica mu/lev low.flac" volume 0.6
            jump setupScenecueva
        "No tenemos mucho más tiempo. Vamos hacia El Nexo.":
            jump pre_nexo

    #jump continuar_nexo

    # Continuar con la historia

label pre_nexo:
    m "Tienes razón."

    m "Debemos de estar muy cerca."

    m "Necesitan que nos demos prisa."

    python:
        environment_items_deleted.append("botiquinleon")
        environment_items_deleted.append("oxigenoleon")

    jump continuar_nexo

label pre_nexo2:
    python:
        #Si no tratas un sintoma a tiempo.
        if "alertahambre" not in environment_items_deleted:
            renpy.jump("setupScenemuertehambre")
        if "alertased" not in environment_items_deleted:
            renpy.jump("setupScenemuertesed")
        if "alertaaire" not in environment_items_deleted:
            renpy.jump("setupScenemuerteaire")
        if "alertadolor" not in environment_items_deleted:
            renpy.jump("setupScenemuertedolor")

    hide screen inventory
    hide screen UI
    hide screen ES

    m "Es interesante que hayamos encontrado esto aquí."

    m "¿Será una algo que nuestros predecesores querrían que encontráramos?"

    m "En cualquier caso, debemos continuar nuestra travesía."

    jump continuar_nexo

label pre_nexo_nada:

    scene marte_crater 
    python:
        #Si no tratas un sintoma a tiempo.
        if "alertahambre" not in environment_items_deleted:
            renpy.jump("setupScenemuertehambre")
        if "alertased" not in environment_items_deleted:
            renpy.jump("setupScenemuertesed")
        if "alertaaire" not in environment_items_deleted:
            renpy.jump("setupScenemuerteaire")
        if "alertadolor" not in environment_items_deleted:
            renpy.jump("setupScenemuertedolor")

    hide screen inventory
    hide screen UI
    hide screen ES

    m "Pues al final no ha servido de nada llegar hasta aquí."

    m "Vaya pérdida de tiempo."

    m "Quizás si hubiéramos tenido las herramientas necesarias hubiera valido la pena."

    m "Como sea, continuemos que ya queda poco."

    jump continuar_nexo

label continuar_nexo:
    hide screen inventory
    hide screen UI
    hide screen ES

    python:
        #Si no tratas un sintoma a tiempo.
        #TUUUU ESTO HABRIA QUE PONERLO EN LA ESCENE DE DESPUES DE LA CUEVA, NO EN ESTA.
        if "alertahambre" not in environment_items_deleted:
            renpy.jump("setupScenemuertehambre")
        if "alertased" not in environment_items_deleted:
            renpy.jump("setupScenemuertesed")
        if "alertaaire" not in environment_items_deleted:
            renpy.jump("setupScenemuerteaire")
        if "alertadolor" not in environment_items_deleted:
            renpy.jump("setupScenemuertedolor")

    scene bg_narrador with Dissolve(2.0)


    play sound "audio/sonidos/pasos_marte.mp3"

    "Con cada paso hacia El Nexo, sientes un palpitar nervioso en tu pecho."

    "La anticipación de lo desconocido y la incertidumbre del peligro potencial se entrelazan en tu mente."

    m "¡Mira!"

    m "Creo que la estoy viendo."

    m "¿Es eso la entrada a El Nexo?"

    "Ves a Yennefer emocionada a la par que asustada."

    m "Mantén los ojos abiertos."

    m "No sabemos lo que puede ocurrir allí."

    jump setupSceneentrada

label antes_de_entrar:
    python:
        #Si no tratas un sintoma a tiempo.
        if "alertahambre" not in environment_items_deleted:
            renpy.jump("setupScenemuertehambre")
        if "alertased" not in environment_items_deleted:
            renpy.jump("setupScenemuertesed")
        if "alertaaire" not in environment_items_deleted:
            renpy.jump("setupScenemuerteaire")
        if "alertadolor" not in environment_items_deleted:
            renpy.jump("setupScenemuertedolor")
    
    hide screen inventory 
    hide screen UI
    hide screen ES
    
    show astronauta_normal at right with Dissolve(1.5)

    stop music fadeout 2

    m "Vale..."

    m "Ha sido un duro viaje, pero parece que hemos llegado a nuestro destino finalmente."

    m "Entramos entonces, ¿no?"

    m "Acabemos con esta investigación de una vez por todas."

    hide astronauta_normal

    $renpy.movie_cutscene("templo.webm")

    play music "audio/musica mu/nexo.mp3" fadein 1 volume 0.4

    jump setupScenesalacentral

label hablar_cadaver:
    hide screen inventory
    hide screen UI

    image cadaver_normal = "Astronauta/yennefer_revivida_normal.png"
    image cadaver_triste = "Astronauta/yennefer_revivida_triste.png"

    "Ves al cadáver abalancerse sobre ti."

    "No tienes tiempo para pensar por qué, simplemente tratas de esquivarlo como puedes."

    $ cont = 0

    #call qte_setup(0.5, 0.5, 0.01, renpy.random.choice(arr_keys), renpy.random.randint(1, 9) * 0.1, renpy.random.randint(1, 9) * 0.1)
    # "Function Call" - see label qte_setup for detail on "function"
    # in the above, I randomly select a key from a previously defined set of keys (arr_keys), and randomise the location

    while cont < 9 and cont >= 0:
        call qte_setup(2.5, 2.5, 0.01, renpy.random.choice(arr_keys), renpy.random.randint(1, 9) * 0.1, renpy.random.randint(1, 9) * 0.1) from _call_qte_setup_2
        # to repeat the qte events until it is missed

    if cont >= 9:

        show cadaver_triste at left with Dissolve(1.0)

        "Parece que se ha cansado."

        "Ahora es tu oportunidad de preguntar qué está pasando."            #CAMBIAR
        
        menu:
            "¡¡Tranquilo!! ¡No queremos hacerte daño!":
                jump hablar_cadaver2
            "¡¡Espera!! ¡¡No somos el enemigo!!":
                jump hablar_cadaver2

    else:
        "Te ha alcanzado un ataque."

        "Al parecer, ha agotado todas sus fuerzas."

        "Ves cómo vuelve a caer rendido."

        jump no_cadaver

        return
    
label no_cadaver:
    m "..."

    m "No ha servido de nada."

    m "No estoy segura de la ética de este suero."

    m "De todas formas, no me sentaba bien jugando a ser Dios."

    jump setupScenesalaizquierda

label despues_cadaver:

    hide cadaver_normal
    hide cadaver_triste
    m "..."

    m "..."

    menu:
        "¿Eras tú, verdad?":
            m "..."

        "¿Estás bien?":
            m "..."

    m "¿Puede ser que alguien esté creando copias nuestras?"

    m "¿Somos unas simples marionetas?"

    m "No tenemos tiempo de darle más vueltas."

    m "Vamos a terminar con esto cuanto antes."

    jump setupScenesalaizquierda

label hablar_cadaver2:
    hide cadaver_triste
    show cadaver_normal at left
    "????" "..."
    "????" "¿Lo habéis usado conmigo, verdad?"
    menu:
        "????" "Si es así, no tenéis mucho tiempo. Decidme qué necesitáis de mí."
        "¿Cuál es tu nombre?":
            hide cadaver_normal
            show cadaver_triste at left
            "????" "Me llamo Yennefer Alisson y soy científica asociada de Astro Cience."
            yen2 "Trabajaba con el astronauta [name]."
            yen2 "No sé qué ha sido de él."
            jump decision1

        "¿Cómo moriste?":
            hide cadaver_normal
            show cadaver_triste at left
            "????" "No conseguí resolver el acertijo del artefacto a tiempo."
            "????" "Mi compañero y yo nos quedamos sin recursos y fallecimos aquí."
            "????" "El artefacto produce una radiación que acaba con la materia orgánica."
            "????" "Es posible que su cuerpo ya haya sido consumido."
            "????" "Deberíais daros prisa."
            jump decision2
 
        "¿Por qué estás aquí?":
            "????" "Se nos encomendó la misión de investigar un extraño artefacto en Marte."
            "????" "Como sabréis, fuimos enviados por el gobierno."
            "????" "Ellos nos dieron el trabajo, y ellos nos traicionaron."
            jump decision3
 
        "¿Sabes algo sobre el artefacto?":
            "????" "Nosotros no conseguimos resolverlo a tiempo."
            "????" "Sin embargo, descubrimos que la pared que hay detrás de mí oculta el orden correcto de la historia."
            "????" "Buscad bien en la sala de la derecha, debería haber un objeto que desencadene el poder del artefacto."
            jump decision4

label decision1:
    hide cadaver_triste
    show cadaver_normal at left
    menu:
        yen2 "¿Qué más queréis saber?"
        "¿Cómo moriste?":
            hide cadaver_normal
            show cadaver_triste at left
            yen2 "No conseguí resolver el acertijo del artefacto a tiempo."
            yen2 "Mi compañero y yo nos quedamos sin recursos y fallecimos aquí."
            yen2 "El artefacto produce una radiación que acaba con la materia orgánica."
            yen2 "Es posible que su cuerpo ya haya sido consumido."
            yen2 "Deberíais daros prisa."
            jump decision12
 
        "¿Por qué estás aquí?":
            yen2 "Se nos encomendó la misión de investigar un extraño artefacto en Marte."
            yen2 "Como sabréis, fuimos enviados por el gobierno."
            yen2 "Ellos nos dieron el trabajo, y ellos nos traicionaron."
            jump decision13
 
        "¿Sabes algo sobre el artefacto?":
            yen2 "Nosotros no conseguimos resolverlo a tiempo."
            yen2 "Sin embargo, descubrimos que la pared que hay detrás de mí oculta el orden correcto de la historia."
            yen2 "Buscad bien en la sala de la derecha, debería haber un objeto que desencadene el poder del artefacto."
            jump decision14

label decision12:
    hide cadaver_triste
    show cadaver_normal at left
    menu:
        yen2 "¿Qué más queréis saber?"
        "¿Por qué estás aquí?":
            yen2 "Se nos encomendó la misión de investigar un extraño artefacto en Marte."
            yen2 "Como sabréis, fuimos enviados por el gobierno."
            yen2 "Ellos nos dieron el trabajo, y ellos nos traicionaron."
            jump despues_cadaver
 
        "¿Sabes algo sobre el artefacto?":
            yen2 "Nosotros no conseguimos resolverlo a tiempo."
            yen2 "Sin embargo, descubrimos que la pared que hay detrás de mí oculta el orden correcto de la historia."
            yen2 "Buscad bien en la sala de la derecha, debería haber un objeto que desencadene el poder del artefacto."
            jump despues_cadaver

label decision13:
    hide cadaver_triste
    show cadaver_normal at left
    menu:
        yen2 "¿Qué más queréis saber?"
        "¿Cómo moriste?":
            hide cadaver_normal
            show cadaver_triste at left
            yen2 "No conseguí resolver el acertijo del artefacto a tiempo."
            yen2 "Mi compañero y yo nos quedamos sin recursos y fallecimos aquí."
            yen2 "El artefacto produce una radiación que acaba con la materia orgánica."
            yen2 "Es posible que su cuerpo ya haya sido consumido."
            yen2 "Deberíais daros prisa."
            jump despues_cadaver

        "¿Sabes algo sobre el artefacto?":
            yen2 "Nosotros no conseguimos resolverlo a tiempo."
            yen2 "Sin embargo, descubrimos que la pared que hay detrás de mí oculta el orden correcto de la historia."
            yen2 "Buscad bien en la sala de la derecha, debería haber un objeto que desencadene el poder del artefacto."
            jump despues_cadaver

label decision14:
    hide cadaver_triste
    show cadaver_normal at left
    menu:
        yen2 "¿Qué más queréis saber?"
        "¿Cómo moriste?":
            hide cadaver_normal
            show cadaver_triste at left
            yen2 "No conseguí resolver el acertijo del artefacto a tiempo."
            yen2 "Mi compañero y yo nos quedamos sin recursos y fallecimos aquí."
            yen2 "El artefacto produce una radiación que acaba con la materia orgánica."
            yen2 "Es posible que su cuerpo ya haya sido consumido."
            yen2 "Deberíais daros prisa."
            jump despues_cadaver
 
        "¿Por qué estás aquí?":
            yen2 "Se nos encomendó la misión de investigar un extraño artefacto en Marte."
            yen2 "Como sabréis, fuimos enviados por el gobierno."
            yen2 "Ellos nos dieron el trabajo, y ellos nos traicionaron."
            jump despues_cadaver

label decision2:
    hide cadaver_triste
    show cadaver_normal at left
    menu:
        "????" "¿Qué más queréis saber?"
        "¿Cuál es tu nombre?":
            hide cadaver_normal
            show cadaver_triste at left
            "????" "Me llamo Yennefer Alisson y soy científica asociada de Astro Cience."
            yen2 "Trabajaba con el astronauta [name]."
            yen2 "No sé qué ha sido de él."
            jump decision12
 
        "¿Por qué estás aquí?":
            "????" "Se nos encomendó la misión de investigar un extraño artefacto en Marte."
            "????" "Como sabréis, fuimos enviados por el gobierno."
            "????" "Ellos nos dieron el trabajo, y ellos nos traicionaron."
            jump decision23
 
        "¿Sabes algo sobre el artefacto?":
            "????" "Nosotros no conseguimos resolverlo a tiempo."
            "????" "Sin embargo, descubrimos que la pared que hay detrás de mí oculta el orden correcto de la historia."
            "????" "Buscad bien en la sala de la derecha, debería haber un objeto que desencadene el poder del artefacto."
            jump decision24

label decision23:
    hide cadaver_triste
    show cadaver_normal at left
    menu:
        "????" "¿Qué más queréis saber?"
        "¿Cuál es tu nombre?":
            hide cadaver_normal
            show cadaver_triste at left
            "????" "Me llamo Yennefer Alisson y soy científica asociada de Astro Cience."
            yen2 "Trabajaba con el astronauta [name]."
            yen2 "No sé qué ha sido de él."
            jump despues_cadaver
 
        "¿Sabes algo sobre el artefacto?":
            "????" "Nosotros no conseguimos resolverlo a tiempo."
            "????" "Sin embargo, descubrimos que la pared que hay detrás de mí oculta el orden correcto de la historia."
            "????" "Buscad bien en la sala de la derecha, debería haber un objeto que desencadene el poder del artefacto."
            jump despues_cadaver

label decision24:
    hide cadaver_triste
    show cadaver_normal at left
    menu:
        "????" "¿Qué más queréis saber?"
        "¿Cuál es tu nombre?":
            hide cadaver_normal
            show cadaver_triste at left
            "????" "Me llamo Yennefer Alisson y soy científica asociada de Astro Cience."
            yen2 "Trabajaba con el astronauta [name]."
            yen2 "No sé qué ha sido de él."
            jump despues_cadaver
 
        "¿Por qué estás aquí?":
            "????" "Se nos encomendó la misión de investigar un extraño artefacto en Marte."
            "????" "Como sabréis, fuimos enviados por el gobierno."
            "????" "Ellos nos dieron el trabajo, y ellos nos traicionaron."
            jump despues_cadaver

label decision3:
    hide cadaver_triste
    show cadaver_normal at left   
    menu:
        "????" "¿Qué más queréis saber?"
        "¿Cuál es tu nombre?":
            hide cadaver_normal
            show cadaver_triste at left
            "????" "Me llamo Yennefer Alisson y soy científica asociada de Astro Cience."
            yen2 "Trabajaba con el astronauta [name]."
            yen2 "No sé qué ha sido de él."
            jump decision13

        "¿Cómo moriste?":
            hide cadaver_normal
            show cadaver_triste at left
            "????" "No conseguí resolver el acertijo del artefacto a tiempo."
            "????" "Mi compañero y yo nos quedamos sin recursos y fallecimos aquí."
            "????" "El artefacto produce una radiación que acaba con la materia orgánica."
            "????" "Es posible que su cuerpo ya haya sido consumido."
            "????" "Deberíais daros prisa."
            jump decision23
 
        "¿Sabes algo sobre el artefacto?":
            "????" "Nosotros no conseguimos resolverlo a tiempo."
            "????" "Sin embargo, descubrimos que la pared que hay detrás de mí oculta el orden correcto de la historia."
            "????" "Buscad bien en la sala de la derecha, debería haber un objeto que desencadene el poder del artefacto."
            jump decision34

label decision34:
    hide cadaver_triste
    show cadaver_normal at left
    menu:
        "????" "¿Qué más queréis saber?"
        "¿Cuál es tu nombre?":
            hide cadaver_normal
            show cadaver_triste at left
            "????" "Me llamo Yennefer Alisson y soy científica asociada de Astro Cience."
            yen2 "Trabajaba con el astronauta [name]."
            yen2 "No sé qué ha sido de él."
            jump despues_cadaver

        "¿Cómo moriste?":
            hide cadaver_normal
            show cadaver_triste at left
            "????" "No conseguí resolver el acertijo del artefacto a tiempo."
            "????" "Mi compañero y yo nos quedamos sin recursos y fallecimos aquí."
            "????" "El artefacto produce una radiación que acaba con la materia orgánica."
            "????" "Es posible que su cuerpo ya haya sido consumido."
            "????" "Deberíais daros prisa."
            jump despues_cadaver

label decision4:
    hide cadaver_triste
    show cadaver_normal at left
    menu:
        "????" "¿Qué más queréis saber?"
        "¿Cuál es tu nombre?":
            hide cadaver_normal
            show cadaver_triste at left
            "????" "Me llamo Yennefer Alisson y soy científica asociada de Astro Cience."
            yen2 "Trabajaba con el astronauta [name]."
            yen2 "No sé qué ha sido de él."
            jump decision14

        "¿Cómo moriste?":
            hide cadaver_normal
            show cadaver_triste at left
            "????" "No conseguí resolver el acertijo del artefacto a tiempo."
            "????" "Mi compañero y yo nos quedamos sin recursos y fallecimos aquí."
            "????" "El artefacto produce una radiación que acaba con la materia orgánica."
            "????" "Es posible que su cuerpo ya haya sido consumido."
            "????" "Deberíais daros prisa."
            jump decision24
 
        "¿Por qué estás aquí?":
            "????" "Se nos encomendó la misión de investigar un extraño artefacto en Marte."
            "????" "Como sabréis, fuimos enviados por el gobierno."
            "????" "Ellos nos dieron el trabajo, y ellos nos traicionaron."
            jump decision34

label antes_del_final:
    hide screen inventory
    hide screen UI
    show bg_narrador with Dissolve(1.0)
    "Al activar el artefacto, ves un portal abrirse ante ti."

    #sonido portal

    m "¡¡Lo hemos conseguido!!"

    m "¡Esta tecnología es un avance para la historia de nuestra civilización!"

    m "¡Tenemos que redactar un informe completo sobre esto!"

    menu:
        "Informar a la base.":
            $renpy.movie_cutscene("Final-2.webm")
            return
        "Entrar al portal.":
            play sound "audio/colocar.ogg"
            image eltioese = "Holograma.png"
            show eltioese at right with Dissolve(1.5)
            "Holograma" "Hacía tiempo que no se activaba este portal."
            "Holograma" "Hace unos años solíamos investigar por aquí."
            "Holograma" "Pero se cerró cuando perdimos el interés por vuestra raza."
            "Holograma" "En cualquier caso, bienvenidos a una civilización tipo II."
            "Holograma" "Que os guíen las estrellas."

            $renpy.movie_cutscene("Final-1.webm")
            return

    # Continuar con la historia

# Resto del código aquí
label eres_tonto:
    hide screen inventory
    hide screen UI

    scene scene-saladerecha-bg

    m "No encontramos nada que haga avanzar la investigación."

    m "Tal vez deberíamos pensar en mandar una señal a la base para volver a casa."
    
    $renpy.movie_cutscene("Final-3.webm")

return


label cortés_1:

    hide cientifica_enfadada
    image cientifica_normal_2 = "cientifica/cientifica_normal_2.png"
    show cientifica_normal_2 at right 

    m "Esto tendrá consecuencias."

    m "Espero que seas consciente de ellas."

    m "Ya te dirán cuáles son. Ahora mismo hay que preocuparnos de lo verdaderamente importante." 

    return


label cabronazo_1:

    hide cientifica_enfadada
    image cientifica_normal_2 = "cientifica/cientifica_normal_2.png"
    show cientifica_normal_2 at right 

    m "No es excusa."

    m "Se te dijo que esto podría pasar."

    m "Debías de estar preparado para ello."

    m "Vas a tener suerte porque no tenemos demasiado tiempo, ya hablaremos de esto en otro momento."

    

    return


    