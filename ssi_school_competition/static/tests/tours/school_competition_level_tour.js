// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_school_competition.school_competition_level_tour", function (require) {
    "use strict";

    var tour = require("web_tour.tour");

    // Flow 1 of every school_competition_level IK: open the School >
    // Configuration > Competition > Competition Levels menu. "Competition"
    // is a level-3 grouping menuitem with no action, so 14.0 renders it as a
    // non-clickable header without data-menu-xmlid and there is no step for
    // it; go straight to the leaf.
    function openLevelList() {
        return [
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the School app",
                trigger: '.o_app[data-menu-xmlid="ssi_school.menu_school_root"]',
            },
            {
                content: "Open the Configuration menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_school.menu_school_configuration"]',
            },
            {
                content: "Open the Competition Levels menu",
                trigger:
                    ".o_menu_sections " +
                    '[data-menu-xmlid="ssi_school_competition.school_competition_level_menu"]',
            },
            {
                // Gate on the destination action, not on any list view.
                content: "Competition Levels list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Competition Levels)",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only.
                },
            },
        ];
    }

    // IK: docs/school_competition_level/01-create.md
    tour.register(
        "ssi_school_competition_school_competition_level_create",
        {test: true, url: "/web"},
        [].concat(openLevelList(), [
            {
                content: "Click New",
                trigger: ".o_list_button_add",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Form is open in edit mode",
                trigger: ".o_form_view.o_form_editable",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Fill in Name",
                trigger: ".o_field_widget[name='name']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOUR-LEVEL-CREATE",
            },
            {
                content: "Fill in Code",
                trigger: ".o_field_widget[name='code']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text /",
            },
            {
                content: "Save the record",
                trigger: ".o_form_button_save",
            },
            {
                content: "Record is saved",
                trigger: ".o_form_view.o_form_readonly",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/school_competition_level/02-edit.md
    tour.register(
        "ssi_school_competition_school_competition_level_edit",
        {test: true, url: "/web"},
        [].concat(openLevelList(), [
            {
                content: "Open the record to edit",
                trigger: ".o_data_row:contains(TOUR-LEVEL-EDIT) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Record form is open",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Click the Edit button",
                trigger: ".o_form_button_edit",
            },
            {
                content: "Form is now editable",
                trigger: ".o_form_view.o_form_editable",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Change Name",
                trigger: ".o_field_widget[name='name']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOUR-LEVEL-EDIT-DONE",
            },
            {
                content: "Save the record",
                trigger: ".o_form_button_save",
            },
            {
                content: "Record is saved",
                trigger: ".o_form_view.o_form_readonly",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/school_competition_level/03-delete.md
    tour.register(
        "ssi_school_competition_school_competition_level_delete",
        {test: true, url: "/web"},
        [].concat(openLevelList(), [
            {
                content: "Open the record to delete",
                trigger: ".o_data_row:contains(TOUR-LEVEL-DELETE) .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Record form is open",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Open the Action menu",
                trigger: ".o_cp_action_menus button:contains(Action)",
            },
            {
                content: "Click Delete",
                // Match the EXACT label: "Archive" shares the menu.
                trigger: ".o_cp_action_menus .o_menu_item a",
                run: function () {
                    var $delete = $(".o_cp_action_menus .o_menu_item a").filter(
                        function () {
                            return $(this).text().trim() === "Delete";
                        }
                    );
                    $delete[0].click();
                },
            },
            {
                content: "Confirm deletion",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            {
                content: "Click the list breadcrumb to return to the list",
                trigger:
                    ".breadcrumb-item.o_back_button a:contains(Competition Levels)",
            },
            {
                content: "Back to the list",
                trigger: ".o_list_view",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );
});
