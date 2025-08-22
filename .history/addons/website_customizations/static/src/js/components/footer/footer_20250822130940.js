odoo.define('your_module_name.footer_js', function (require) {
    "use strict";

    $(document).ready(function () {
        $("#custom_footer a").hover(
            function () { $(this).css("text-decoration", "underline"); },
            function () { $(this).css("text-decoration", "none"); }
        );
    });
});
