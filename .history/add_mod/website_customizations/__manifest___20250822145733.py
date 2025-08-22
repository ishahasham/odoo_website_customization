{
    'name': 'Website Customizations',
    'version': '1.0',
    'summary': 'Custom CSS and JS for website animations',
    'category': 'Website',
    'depends': ['base', 'web', 'website'],
    'data': [
        # Security
        'security/ir.model.access.csv',

        # Assets
        'views/assets.xml',

        # Navbar Components
        'views/components/navbar/navbar_base.xml',
        'views/components/navbar/navbar_logo.xml',
        'views/components/navbar/navbar_desktop_links.xml',
        'views/components/navbar/navbar_desktop_button.xml',
        'views/components/navbar/navbar_mobile_button.xml',
        'views/components/navbar/navbar_mobile_menu.xml',

        # Footer Components
        'views/components/footer/footer_brand.xml',
        'views/components/footer/footer_company.xml',
        'views/components/footer/footer_resources.xml',
        'views/components/footer/footer_social.xml',
        'views/components/footer/footer_bottom.xml',
        'views/components/footer/footer_main.xml',
    ],
    'assets': {
        'web.assets_frontend': [
            # Navbar CSS + JS
            'website_customizations/static/src/css/components/navbar/navbar.css',
            'website_customizations/static/src/js/components/navbar/navbar.js',

            # Footer CSS + JS
            'website_customizations/static/src/css/components/footer/footer.css',
            'website_customizations/static/src/js/components/footer/footer.js',
        ],
    },
    # 'installable': True,
    # 'application': False,
    'license': 'LGPL-3',
}
