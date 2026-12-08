import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

logger.debug("loading %s", path)
logger.info("loaded %d notes", len(notes))
logger.warning("skipping malformed record %d", index)
logger.error("could not write %s: %s", path, err)
