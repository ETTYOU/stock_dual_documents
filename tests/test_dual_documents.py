# -*- coding: utf-8 -*-
# Part of Stock Dual Documents Module.
#
# Tests unitaires pour vérifier :
# - L'existence du groupe de sécurité
# - L'existence de l'action de rapport Bon de Sortie
# - La génération PDF du Bon de Sortie (état en cours)

from odoo.tests.common import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestDualDocuments(TransactionCase):
    """
    Tests unitaires pour le module Stock Dual Documents.

    Vérifie que le rapport Bon de Sortie peut être généré correctement
    et que le groupe de sécurité est défini.
    """

    @classmethod
    def setUpClass(cls):
        """Prépare les données de test communes."""
        super().setUpClass()

        # Référence au groupe de sécurité
        cls.group_bs = cls.env.ref(
            'stock_dual_documents.group_print_bon_sortie'
        )

        # Partenaire client
        cls.partner = cls.env['res.partner'].create({
            'name': 'Client Test Dual Docs',
            'city': 'Témara',
        })

        # Produit consommable pour les tests
        cls.product = cls.env['product.product'].create({
            'name': 'Produit Test Dual',
            'default_code': 'REF001',
            'type': 'consu',
            'uom_id': cls.env.ref('uom.product_uom_unit').id,
        })

        # Type de picking sortant (livraison standard)
        cls.picking_type_out = cls.env['stock.picking.type'].search([
            ('code', '=', 'outgoing'),
            ('warehouse_id.company_id', '=', cls.env.company.id),
        ], limit=1)

    def _create_outgoing_picking(self):
        """
        Crée un picking sortant avec un mouvement de stock.
        :return: stock.picking record
        """
        picking = self.env['stock.picking'].create({
            'picking_type_id': self.picking_type_out.id,
            'partner_id': self.partner.id,
            'location_id': self.picking_type_out.default_location_src_id.id,
            'location_dest_id': self.picking_type_out.default_location_dest_id.id,
            'move_ids': [(0, 0, {
                'name': self.product.display_name,
                'product_id': self.product.id,
                'product_uom_qty': 10.0,
                'product_uom': self.product.uom_id.id,
                'location_id': self.picking_type_out.default_location_src_id.id,
                'location_dest_id': self.picking_type_out.default_location_dest_id.id,
            })],
        })
        picking.action_confirm()

        return picking

    # =================================================================
    # TEST 1 : Groupe de sécurité existe
    # =================================================================
    def test_01_security_group_exists(self):
        """Vérifie que le groupe de sécurité est créé."""
        self.assertTrue(self.group_bs, "Le groupe 'Impression Bon de Sortie' doit exister.")

    # =================================================================
    # TEST 2 : Groupe hérite de stock_user
    # =================================================================
    def test_02_group_inherits_stock_user(self):
        """Vérifie que le groupe hérite de stock.group_stock_user."""
        stock_user = self.env.ref('stock.group_stock_user')
        self.assertIn(
            stock_user, self.group_bs.implied_ids,
            "Le groupe BS doit hériter de stock.group_stock_user."
        )

    # =================================================================
    # TEST 3 : Action de rapport existe
    # =================================================================
    def test_03_report_action_exists(self):
        """Vérifie que l'action de rapport Bon de Sortie est déclarée."""
        report_bs = self.env.ref(
            'stock_dual_documents.action_report_bon_sortie'
        )
        self.assertTrue(report_bs, "L'action de rapport BS doit exister.")
        self.assertEqual(report_bs.model, 'stock.picking')

    # =================================================================
    # TEST 4 : PDF Bon de Sortie (état en cours)
    # =================================================================
    def test_04_pdf_bon_sortie(self):
        """
        Vérifie que le PDF du Bon de Sortie peut être généré
        pour un picking en cours de préparation.
        """
        picking = self._create_outgoing_picking()
        self.assertIn(picking.state, ('confirmed', 'assigned', 'waiting'))

        report = self.env.ref(
            'stock_dual_documents.action_report_bon_sortie'
        )
        pdf_content, _ = report._render_qweb_pdf(
            report.report_name, picking.ids
        )
        self.assertTrue(
            pdf_content,
            "Le PDF du Bon de Sortie doit être généré sans erreur."
        )
