# -*- coding: utf-8 -*-
# Part of Stock Dual Documents Module.
# Bon de Sortie interne uniquement (Bon de Livraison géré par standard Odoo).
{
    'name': 'Stock Dual Documents',
    'version': '19.0.1.0.1',
    'category': 'Inventory/Inventory',
    'summary': 'Bon de Sortie interne personnalisé',
    'description': """
Stock Dual Documents
====================
Ce module ajoute un document logistique interne personnalisé :

- **Bon de Sortie interne** : document de préparation pour l'équipe magasin.
  Affiche les quantités demandées (product_uom_qty via move_ids).
  Imprimable lorsque l'opération est en cours de préparation.
  Layout spécifique selon modèle PDF fourni (FREELAB Diagnostics).

Note : Le Bon de Livraison client est géré par le standard Odoo.

Fonctionnalités :
-----------------
* Rapport QWeb "Bon de Sortie" personnalisé.
* Bouton d'impression dans le header des transferts sortants.
* Groupe de sécurité dédié pour contrôler l'impression.
* Aucune modification du système standard.
""",
    'author': 'Custom',
    'website': '',
    'license': 'LGPL-3',
    'depends': [
        'stock',
    ],
    'data': [
        'security/dual_documents_security.xml',
        'report/report_actions.xml',
        'report/report_bon_sortie.xml',
        'report/report_delivery_slip_override.xml',
        'views/stock_picking_views.xml',
    ],
    'demo': [],
    'installable': True,
    'application': False,
    'auto_install': False,
}
