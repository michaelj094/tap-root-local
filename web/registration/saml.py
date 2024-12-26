import base64
import logging
from onelogin.saml2.settings import OneLogin_Saml2_Settings
from django.conf import settings

logger = logging.getLogger(__name__)

def build_saml_settings(partner, request):
    # Load signing cert/key from Django settings or another store
    sp_certificate = settings.SAML_SIGN_CERT  # these would be loaded from your config
    sp_private_key = settings.SAML_SIGN_KEY

    # Include the port in the base URL if it's not the default port
    base_url = f"https://{request.get_host()}"
    
    logger.info(f"SAML: Base URL: {base_url}")
    
    if partner.slug == "comcast":
        entity_id = "https://sts.windows.net/906aefe9-76a7-4f65-b82d-5ec20775d5aa/"
    elif partner.slug == "servicenow":
        entity_id = "http://www.okta.com/exk1mauv466KSvRn20h8"

    saml_settings = {
        "strict": False,
        "debug": settings.DEBUG,
        "sp": {
            "entityId": f"{base_url}/saml/metadata", 
            "assertionConsumerService": {
                "url": f"{base_url}/saml/acs",
                "binding": "urn:oasis:names:tc:SAML:2.0:bindings:HTTP-POST",
            },
            "x509cert": sp_certificate,
            "privateKey": sp_private_key,
        },
        "idp": {
            "entityId": entity_id,
            "singleSignOnService": {
                "url": partner.saml_sign_in_uri,
                "binding": "urn:oasis:names:tc:SAML:2.0:bindings:HTTP-Redirect",
            },
            "x509cert": partner.saml_certificate.strip(),
        },
        "security": {
            "authnRequestsSigned": partner.signing_enabled,
            "logoutRequestSigned": partner.signing_enabled,
            "logoutResponseSigned": partner.signing_enabled,
            "wantAssertionsSigned": partner.signing_enabled,
            "wantMessagesSigned": False,
        }
    }

    # Map partner.signature_method to python-saml digest/signature methods if needed
    # python-saml uses constants from onelogin.saml2.constants
    from onelogin.saml2.constants import OneLogin_Saml2_Constants
    digest_method_map = {
        'sha1': OneLogin_Saml2_Constants.SHA1,
        'sha256': OneLogin_Saml2_Constants.SHA256,
        'sha384': OneLogin_Saml2_Constants.SHA384,
        'sha512': OneLogin_Saml2_Constants.SHA512,
    }
    sign_method_map = {
        'sha1': OneLogin_Saml2_Constants.RSA_SHA1,
        'sha256': OneLogin_Saml2_Constants.RSA_SHA256,
        'sha384': OneLogin_Saml2_Constants.RSA_SHA384,
        'sha512': OneLogin_Saml2_Constants.RSA_SHA512,
    }

    saml_settings["security"]["signatureAlgorithm"] = sign_method_map.get(partner.signature_method, OneLogin_Saml2_Constants.RSA_SHA256)
    saml_settings["security"]["digestAlgorithm"] = digest_method_map.get(partner.signature_method, OneLogin_Saml2_Constants.SHA256)

    return OneLogin_Saml2_Settings(settings=saml_settings)
